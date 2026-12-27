---
title: "SDL_GetTextureColorModFloat(3)"
name: "sdl_gettexturecolormodfloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettexturecolormodfloat/"
description: "SDL_GetTextureColorModFloat – Get the additional color value multiplied into render copy operations."
---

<p>SDL_GetTextureColorModFloat – Get the additional color value multiplied into render copy operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetTextureColorModFloat(SDL_Texture *texture, float *r, float *g, float *b);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to query.</dd> 
<dt><i>r</i></dt> 
<dd>a pointer filled in with the current red color value.</dd> 
<dt><i>g</i></dt> 
<dd>a pointer filled in with the current green color value.</dd> 
<dt><i>b</i></dt> 
<dd>a pointer filled in with the current blue color value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTextureAlphaModFloat</b>(3), <b>SDL_GetTextureColorMod</b>(3), <b>SDL_SetTextureColorModFloat</b>(3)</p>
