---
title: "SDL_CameraPosition(3)"
name: "sdl_cameraposition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_cameraposition/"
description: "SDL_CameraPosition – The position of camera in relation to system device."
---

<p>SDL_CameraPosition – The position of camera in relation to system device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
typedef enum SDL_CameraPosition
{
    SDL_CAMERA_POSITION_UNKNOWN,
    SDL_CAMERA_POSITION_FRONT_FACING,
    SDL_CAMERA_POSITION_BACK_FACING
} SDL_CameraPosition;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetCameraPosition</b>(3)</p>
