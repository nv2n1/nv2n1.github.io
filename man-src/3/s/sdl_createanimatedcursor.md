---
title: "SDL_CreateAnimatedCursor(3)"
name: "sdl_createanimatedcursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createanimatedcursor/"
description: "SDL_CreateAnimatedCursor – Create an animated color cursor."
---

<p>SDL_CreateAnimatedCursor – Create an animated color cursor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
SDL_Cursor* SDL_CreateAnimatedCursor(SDL_CursorFrameInfo *frames,
                                     int frame_count,
                                     int hot_x,
                                     int hot_y);</code></pre><h2>DESCRIPTION</h2>
<p>Animated cursors are composed of a sequential array of frames, specified as surfaces and durations in an array of <b>SDL_CursorFrameInfo</b> structs. The hot spot coordinates are universal to all frames, and all frames must have the same dimensions.</p>
<p>Frame durations are specified in milliseconds. A duration of 0 implies an infinite frame time, and the animation will stop on that frame. To create a one-shot animation, set the duration of the last frame in the sequence to 0.</p>
<p>If this function is passed surfaces with alternate representations added with <b>SDL_AddSurfaceAlternateImage</b>(), the surfaces will be interpreted as the content to be used for 100% display scale, and the alternate representations will be used for high DPI situations. For example, if the original surfaces are 32x32, then on a 2x macOS display or 200% display scale on Windows, a 64x64 version of the image will be used, if available. If a matching version of the image isn't available, the closest larger size image will be downscaled to the appropriate size and be used instead, if available. Otherwise, the closest smaller image will be upscaled and be used instead.</p>
<p>If the underlying platform does not support animated cursors, this function will fall back to creating a static color cursor using the first frame in the sequence.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>frames</i></dt> 
<dd>an array of cursor images composing the animation.</dd> 
<dt><i>frame_count</i></dt> 
<dd>the number of frames in the sequence.</dd> 
<dt><i>hot_x</i></dt> 
<dd>the x position of the cursor hot spot.</dd> 
<dt><i>hot_y</i></dt> 
<dd>the y position of the cursor hot spot.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the new cursor on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddSurfaceAlternateImage</b>(3), <b><a href="/docs/linux/man/3-sdl_createcursor/">SDL_CreateCursor</a></b>(3), <b>SDL_CreateColorCursor</b>(3), <b>SDL_CreateSystemCursor</b>(3), <b>SDL_DestroyCursor</b>(3), <b><a href="/docs/linux/man/3-sdl_setcursor/">SDL_SetCursor</a></b>(3)</p>
