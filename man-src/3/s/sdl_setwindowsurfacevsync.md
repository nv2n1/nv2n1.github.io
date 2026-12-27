---
title: "SDL_SetWindowSurfaceVSync(3)"
name: "sdl_setwindowsurfacevsync"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowsurfacevsync/"
description: "SDL_SetWindowSurfaceVSync – Toggle VSync for the window surface."
---

<p>SDL_SetWindowSurfaceVSync – Toggle VSync for the window surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowSurfaceVSync(SDL_Window *window, int vsync);
#define SDL_WINDOW_SURFACE_VSYNC_DISABLED 0
#define SDL_WINDOW_SURFACE_VSYNC_ADAPTIVE (-1)</code></pre><h2>DESCRIPTION</h2>
<p>When a window surface is created, vsync defaults to <b>SDL_WINDOW_SURFACE_VSYNC_DISABLED</b>.</p>
<p>The <b>vsync</b> parameter can be 1 to synchronize present with every vertical refresh, 2 to synchronize present with every second vertical refresh, etc., <b>SDL_WINDOW_SURFACE_VSYNC_ADAPTIVE</b> for late swap tearing (adaptive vsync), or <b>SDL_WINDOW_SURFACE_VSYNC_DISABLED</b> to disable. Not every value is supported by every driver, so you should check the return value to see whether the requested setting is supported.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window.</dd> 
<dt><i>vsync</i></dt> 
<dd>the vertical refresh sync interval.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowSurfaceVSync</b>(3)</p>
