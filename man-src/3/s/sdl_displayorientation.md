---
title: "SDL_DisplayOrientation(3)"
name: "sdl_displayorientation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_displayorientation/"
description: "SDL_DisplayOrientation – Display orientation values; the way a display is rotated."
---

<p>SDL_DisplayOrientation – Display orientation values; the way a display is rotated.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
typedef enum SDL_DisplayOrientation
{
    SDL_ORIENTATION_UNKNOWN,            /**&lt; The display orientation can't be determined */
    SDL_ORIENTATION_LANDSCAPE,          /**&lt; The display is in landscape mode, with the right side up, relative to portrait mode */
    SDL_ORIENTATION_LANDSCAPE_FLIPPED,  /**&lt; The display is in landscape mode, with the left side up, relative to portrait mode */
    SDL_ORIENTATION_PORTRAIT,           /**&lt; The display is in portrait mode */
    SDL_ORIENTATION_PORTRAIT_FLIPPED    /**&lt; The display is in portrait mode, upside down */
} SDL_DisplayOrientation;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
