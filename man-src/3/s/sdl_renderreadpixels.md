---
title: "SDL_RenderReadPixels(3)"
name: "sdl_renderreadpixels"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderreadpixels/"
description: "SDL_RenderReadPixels – Read pixels from the current rendering target."
---

<p>SDL_RenderReadPixels – Read pixels from the current rendering target.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Surface * SDL_RenderReadPixels(SDL_Renderer *renderer, const SDL_Rect *rect);</code></pre><h2>DESCRIPTION</h2>
<p>The returned surface contains pixels inside the desired area clipped to the current viewport, and should be freed with <b>SDL_DestroySurface</b>().</p>
<p>Note that this returns the actual pixels on the screen, so if you are using logical presentation you should use <b>SDL_GetRenderLogicalPresentationRect</b>() to get the area containing your content.</p>
<p><b>WARNING</b>: This is a very slow operation, and should not be used frequently. If you're using this on the main rendering target, it should be called after rendering and before <b>SDL_RenderPresent</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>rect</i></dt> 
<dd>an <b>SDL_Rect</b> structure representing the area to read, which will be clipped to the current viewport, or NULL for the entire viewport.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>SDL_Surface</b> on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
