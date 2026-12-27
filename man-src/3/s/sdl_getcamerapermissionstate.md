---
title: "SDL_GetCameraPermissionState(3)"
name: "sdl_getcamerapermissionstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcamerapermissionstate/"
description: "SDL_GetCameraPermissionState – Query if camera access has been approved by the user."
---

<p>SDL_GetCameraPermissionState – Query if camera access has been approved by the user.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
SDL_CameraPermissionState SDL_GetCameraPermissionState(SDL_Camera *camera);</code></pre><h2>DESCRIPTION</h2>
<p>Cameras will not function between when the device is opened by the app and when the user permits access to the hardware. On some platforms, this presents as a popup dialog where the user has to explicitly approve access; on others the approval might be implicit and not alert the user at all.</p>
<p>This function can be used to check the status of that approval. It will return <b>SDL_CAMERA_PERMISSION_STATE_PENDING</b> if waiting for user response, <b>SDL_CAMERA_PERMISSION_STATE_APPROVED</b> if the camera is approved for use, and <b>SDL_CAMERA_PERMISSION_STATE_DENIED</b> if the user denied access.</p>
<p>Instead of polling with this function, you can wait for a <b>SDL_EVENT_CAMERA_DEVICE_APPROVED</b> (or <b>SDL_EVENT_CAMERA_DEVICE_DENIED</b>) event in the standard SDL event loop, which is guaranteed to be sent once when permission to use the camera is decided.</p>
<p>If a camera is declined, there's nothing to be done but call <b>SDL_CloseCamera</b>() to dispose of it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>camera</i></dt> 
<dd>the opened camera device to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_CameraPermissionState</b> value indicating if access is granted, or <b>SDL_CAMERA_PERMISSION_STATE_PENDING</b> if the decision is still pending.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenCamera</b>(3), <b>SDL_CloseCamera</b>(3)</p>
