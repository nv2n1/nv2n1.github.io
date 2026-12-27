---
title: "SDL_FlashOperation(3)"
name: "sdl_flashoperation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_flashoperation/"
description: "SDL_FlashOperation – Window flash operation."
---

<p>SDL_FlashOperation – Window flash operation.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
typedef enum SDL_FlashOperation
{
    SDL_FLASH_CANCEL,                   /**&lt; Cancel any window flash state */
    SDL_FLASH_BRIEFLY,                  /**&lt; Flash the window briefly to get attention */
    SDL_FLASH_UNTIL_FOCUSED             /**&lt; Flash the window until it gets focus */
} SDL_FlashOperation;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
