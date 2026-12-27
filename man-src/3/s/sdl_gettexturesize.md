---
title: "SDL_GetTextureSize(3)"
name: "sdl_gettexturesize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettexturesize/"
description: "SDL_GetTextureSize – Get the size of a texture, as floating point values."
---

<p>SDL_GetTextureSize – Get the size of a texture, as floating point values.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetTextureSize(SDL_Texture *texture, float *w, float *h);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to query.</dd> 
<dt><i>w</i></dt> 
<dd>a pointer filled in with the width of the texture in pixels. This argument can be NULL if you don't need this information.</dd> 
<dt><i>h</i></dt> 
<dd>a pointer filled in with the height of the texture in pixels. This argument can be NULL if you don't need this information.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
