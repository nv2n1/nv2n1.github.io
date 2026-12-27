---
title: "SDL_GetRenderSafeArea(3)"
name: "sdl_getrendersafearea"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrendersafearea/"
description: "SDL_GetRenderSafeArea – Get the safe area for rendering within the current viewport."
---

<p>SDL_GetRenderSafeArea – Get the safe area for rendering within the current viewport.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetRenderSafeArea(SDL_Renderer *renderer, SDL_Rect *rect);</code></pre><h2>DESCRIPTION</h2>
<p>Some devices have portions of the screen which are partially obscured or not interactive, possibly due to on-screen controls, curved edges, camera notches, TV overscan, etc. This function provides the area of the current viewport which is safe to have interactible content. You should continue rendering into the rest of the render target, but it should not contain visually important or interactible content.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>rect</i></dt> 
<dd>a pointer filled in with the area that is safe for interactive content.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
