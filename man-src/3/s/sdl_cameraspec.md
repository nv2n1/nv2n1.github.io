---
title: "SDL_CameraSpec(3)"
name: "sdl_cameraspec"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_cameraspec/"
description: "SDL_CameraSpec – The details of an output format for a camera device."
---

<p>SDL_CameraSpec – The details of an output format for a camera device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
typedef struct SDL_CameraSpec
{
    SDL_PixelFormat format;     /**&lt; Frame format */
    SDL_Colorspace colorspace;  /**&lt; Frame colorspace */
    int width;                  /**&lt; Frame width */
    int height;                 /**&lt; Frame height */
    int framerate_numerator;     /**&lt; Frame rate numerator ((num / denom) == FPS, (denom / num) == duration in seconds) */
    int framerate_denominator;   /**&lt; Frame rate denominator ((num / denom) == FPS, (denom / num) == duration in seconds) */
} SDL_CameraSpec;</code></pre><h2>DESCRIPTION</h2>
<p>Cameras often support multiple formats; each one will be encapsulated in this struct.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetCameraSupportedFormats</b>(3), <b>SDL_GetCameraFormat</b>(3)</p>
