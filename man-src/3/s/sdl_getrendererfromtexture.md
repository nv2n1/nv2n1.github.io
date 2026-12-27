---
title: "SDL_GetRendererFromTexture(3)"
name: "sdl_getrendererfromtexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrendererfromtexture/"
description: "SDL_GetRendererFromTexture – Get the renderer that created an SDL_Texture."
---

<p>SDL_GetRendererFromTexture – Get the renderer that created an <b>SDL_Texture</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Renderer * SDL_GetRendererFromTexture(SDL_Texture *texture);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the <b>SDL_Renderer</b> that created the texture, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
