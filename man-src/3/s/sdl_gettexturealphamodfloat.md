---
title: "SDL_GetTextureAlphaModFloat(3)"
name: "sdl_gettexturealphamodfloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettexturealphamodfloat/"
description: "SDL_GetTextureAlphaModFloat – Get the additional alpha value multiplied into render copy operations."
---

<p>SDL_GetTextureAlphaModFloat – Get the additional alpha value multiplied into render copy operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetTextureAlphaModFloat(SDL_Texture *texture, float *alpha);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to query.</dd> 
<dt><i>alpha</i></dt> 
<dd>a pointer filled in with the current alpha value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTextureAlphaMod</b>(3), <b>SDL_GetTextureColorModFloat</b>(3), <b>SDL_SetTextureAlphaModFloat</b>(3)</p>
