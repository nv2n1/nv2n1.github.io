---
title: "SDL_CameraPermissionState(3)"
name: "sdl_camerapermissionstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_camerapermissionstate/"
description: "SDL_CameraPermissionState – The current state of a request for camera access."
---

<p>SDL_CameraPermissionState – The current state of a request for camera access.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
typedef enum SDL_CameraPermissionState
{
    SDL_CAMERA_PERMISSION_STATE_DENIED = -1,
    SDL_CAMERA_PERMISSION_STATE_PENDING,
    SDL_CAMERA_PERMISSION_STATE_APPROVED
} SDL_CameraPermissionState;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetCameraPermissionState</b>(3)</p>
