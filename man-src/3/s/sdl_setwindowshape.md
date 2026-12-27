---
title: "SDL_SetWindowShape(3)"
name: "sdl_setwindowshape"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowshape/"
description: "SDL_SetWindowShape – Set the shape of a transparent window."
---

<p>SDL_SetWindowShape – Set the shape of a transparent window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowShape(SDL_Window *window, SDL_Surface *shape);</code></pre><h2>DESCRIPTION</h2>
<p>This sets the alpha channel of a transparent window and any fully transparent areas are also transparent to mouse clicks. If you are using something besides the SDL render API, then you are responsible for drawing the alpha channel of the window to match the shape alpha channel to get consistent cross-platform results.</p>
<p>The shape is copied inside this function, so you can free it afterwards. If your shape surface changes, you should call <b>SDL_SetWindowShape</b>() again to update the window. This is an expensive operation, so should be done sparingly.</p>
<p>The window must have been created with the <b>SDL_WINDOW_TRANSPARENT</b> flag.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window.</dd> 
<dt><i>shape</i></dt> 
<dd>the surface representing the shape of the window, or NULL to remove any current shape.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
