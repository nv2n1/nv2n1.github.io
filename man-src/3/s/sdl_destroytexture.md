---
title: "SDL_DestroyTexture(3)"
name: "sdl_destroytexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroytexture/"
description: "SDL_DestroyTexture – Destroy the specified texture."
---

<p>SDL_DestroyTexture – Destroy the specified texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
void SDL_DestroyTexture(SDL_Texture *texture);</code></pre><h2>DESCRIPTION</h2>
<p>Passing NULL or an otherwise invalid texture will set the SDL error message to &quot;Invalid texture&quot;.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateTexture</b>(3), <b>SDL_CreateTextureFromSurface</b>(3)</p>
