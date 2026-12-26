---
title: "sdl_createcursor(3)"
name: "sdl_createcursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createcursor/"
description: "SDL_CreateCursor – Create a cursor using the specified bitmap data and mask (in MSB format)."
---

<p>SDL_CreateCursor – Create a cursor using the specified bitmap data and mask (in MSB format).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
SDL_Cursor * SDL_CreateCursor(const Uint8 *data,
                         const Uint8 *mask,
                         int w, int h, int hot_x,
                         int hot_y);</code></pre><h2>DESCRIPTION</h2>
<p><b>mask</b> has to be in MSB (Most Significant Bit) format.</p>
<p>The cursor width <b></b>(<b>w</b>) must be a multiple of 8 bits.</p>
<p>The cursor is created in black and white according to the following:</p>
<p>• data=0, mask=1: white</p>
<p>• data=1, mask=1: black</p>
<p>• data=0, mask=0: transparent</p>
<p>• data=1, mask=0: inverted color if possible, black if not.</p>
<p>Cursors created with this function must be freed with <b>SDL_DestroyCursor</b>().</p>
<p>If you want to have a color cursor, or create your cursor from an <b>SDL_Surface</b>, you should use <b>SDL_CreateColorCursor</b>(). Alternately, you can hide the cursor and draw your own as part of your game's rendering, but it will be bound to the framerate.</p>
<p>Also, <b>SDL_CreateSystemCursor</b>() is available, which provides several readily-available system cursors to pick from.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>the color value for each pixel of the cursor.</dd> 
<dt><i>mask</i></dt> 
<dd>the mask value for each pixel of the cursor.</dd> 
<dt><i>w</i></dt> 
<dd>the width of the cursor.</dd> 
<dt><i>h</i></dt> 
<dd>the height of the cursor.</dd> 
<dt><i>hot_x</i></dt> 
<dd>the x-axis offset from the left of the cursor image to the mouse x position, in the range of 0 to <b>w</b> - 1.</dd> 
<dt><i>hot_y</i></dt> 
<dd>the y-axis offset from the top of the cursor image to the mouse y position, in the range of 0 to <b>h</b> - 1.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new cursor with the specified parameters on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateAnimatedCursor</b>(3), <b>SDL_CreateColorCursor</b>(3), <b>SDL_CreateSystemCursor</b>(3), <b>SDL_DestroyCursor</b>(3), <b><a href="/docs/linux/man/3-sdl_setcursor/">SDL_SetCursor</a></b>(3)</p>
