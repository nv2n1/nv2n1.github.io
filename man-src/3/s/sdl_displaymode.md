---
title: "SDL_DisplayMode(3)"
name: "sdl_displaymode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_displaymode/"
description: "SDL_DisplayMode – The structure that defines a display mode."
---

<p>SDL_DisplayMode – The structure that defines a display mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
typedef struct SDL_DisplayMode
{
    SDL_DisplayID displayID;        /**&lt; the display this mode is associated with */
    SDL_PixelFormat format;         /**&lt; pixel format */
    int w;                          /**&lt; width */
    int h;                          /**&lt; height */
    float pixel_density;            /**&lt; scale converting size to pixels (e.g. a 1920x1080 mode with 2.0 scale would have 3840x2160 pixels) */
    float refresh_rate;             /**&lt; refresh rate (or 0.0f for unspecified) */
    int refresh_rate_numerator;     /**&lt; precise refresh rate numerator (or 0 for unspecified) */
    int refresh_rate_denominator;   /**&lt; precise refresh rate denominator */
    SDL_DisplayModeData *internal;  /**&lt; Private */
} SDL_DisplayMode;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetFullscreenDisplayModes</b>(3), <b>SDL_GetDesktopDisplayMode</b>(3), <b>SDL_GetCurrentDisplayMode</b>(3), <b>SDL_SetWindowFullscreenMode</b>(3), <b>SDL_GetWindowFullscreenMode</b>(3)</p>
