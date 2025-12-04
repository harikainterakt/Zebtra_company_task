odoo.define('b_a.live_photo_button', function (require) {
    "use strict";

    const FormController = require('web.FormController');
    const core = require('web.core');
    const rpc = require('web.rpc');
    const Dialog = require('web.Dialog');

    console.log("✅ live_photo_button JS loaded");

    const LivePhotoController = FormController.include({
        _onButtonClicked: function (event) {
            console.log("🔘 Button clicked: ", event.data.attrs.name);

            if (event.data.attrs.name === 'capture_live_photo') {
                console.log("📸 Capture Live Photo button triggered");
                this._captureLivePhoto(event);
                event.stopPropagation();
                return;
            }
            console.log("➡️ Default _onButtonClicked path");
            this._super.apply(this, arguments);
        },

        _captureLivePhoto: function () {
            console.log("📷 _captureLivePhoto function entered");

            const self = this;
            const video = document.createElement('video');
            const canvas = document.createElement('canvas');
            const snapBtn = document.createElement('button');
            snapBtn.innerText = 'Take Snapshot';

            const wrapper = document.createElement('div');
            wrapper.appendChild(video);
            wrapper.appendChild(document.createElement('br'));
            wrapper.appendChild(snapBtn);

            const dialog = new Dialog(this, {
                title: "Live Photo Capture",
                $content: $(wrapper),
                buttons: [],
            });

            dialog.opened().then(() => {
                console.log("📦 Dialog opened. Requesting camera access...");
                navigator.mediaDevices.getUserMedia({ video: true }).then((stream) => {
                    console.log("✅ Camera access granted");
                    video.srcObject = stream;
                    video.play();

                    snapBtn.onclick = () => {
                        console.log("📸 Snapshot button clicked");

                        canvas.width = video.videoWidth;
                        canvas.height = video.videoHeight;
                        canvas.getContext('2d').drawImage(video, 0, 0);
                        const dataURL = canvas.toDataURL('image/png');
                        console.log("🖼️ Image captured");

                        const recordId = self.model.id;
                        console.log("🆔 Record ID: ", recordId);

                        rpc.query({
                            model: 'bank.application',
                            method: 'save_live_photo',
                            args: [recordId, dataURL],
                        }).then(() => {
                            console.log("✅ Photo saved via RPC");
                            dialog.close();
                            self.reload();
                        }).catch((err) => {
                            console.error("❌ Error in RPC: ", err);
                        });
                    };
                }).catch((err) => {
                    console.error("❌ Camera access denied or error: ", err);
                    alert("Camera permission denied or not available.");
                    dialog.close();
                });
            });

            dialog.open();
        },
    });

    return LivePhotoController;
});
