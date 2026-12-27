---
title: "SDL_GetRenderWindow(3)"
name: "sdl_getrenderwindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrenderwindow/"
description: "SDL_GetRenderWindow – Get the window associated with a renderer."
---

<p>SDL_GetRenderWindow – Get the window associated with a renderer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Window * SDL_GetRenderWindow(SDL_Renderer *renderer);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the window on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
