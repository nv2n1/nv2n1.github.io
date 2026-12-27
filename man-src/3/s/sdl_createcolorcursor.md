---
title: "SDL_CreateColorCursor(3)"
name: "sdl_createcolorcursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createcolorcursor/"
description: "SDL_CreateColorCursor – Create a color cursor."
---

<p>SDL_CreateColorCursor – Create a color cursor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
SDL_Cursor * SDL_CreateColorCursor(SDL_Surface *surface,
                              int hot_x,
                              int hot_y);</code></pre><h2>DESCRIPTION</h2>
<p>If this function is passed a surface with alternate representations added with <b>SDL_AddSurfaceAlternateImage</b>(), the surface will be interpreted as the content to be used for 100% display scale, and the alternate representations will be used for high DPI situations if <b>SDL_HINT_MOUSE_DPI_SCALE_CURSORS</b> is enabled. For example, if the original surface is 32x32, then on a 2x macOS display or 200% display scale on Windows, a 64x64 version of the image will be used, if available. If a matching version of the image isn't available, the closest larger size image will be downscaled to the appropriate size and be used instead, if available. Otherwise, the closest smaller image will be upscaled and be used instead.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>an <b>SDL_Surface</b> structure representing the cursor image.</dd> 
<dt><i>hot_x</i></dt> 
<dd>the x position of the cursor hot spot.</dd> 
<dt><i>hot_y</i></dt> 
<dd>the y position of the cursor hot spot.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the new cursor on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddSurfaceAlternateImage</b>(3), <b>SDL_CreateAnimatedCursor</b>(3), <b><a href="/docs/linux/man/3-sdl_createcursor/">SDL_CreateCursor</a></b>(3), <b>SDL_CreateSystemCursor</b>(3), <b>SDL_DestroyCursor</b>(3), <b><a href="/docs/linux/man/3-sdl_setcursor/">SDL_SetCursor</a></b>(3)</p>
