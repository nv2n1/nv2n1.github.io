---
title: "SDL_SetTextureAlphaModFloat(3)"
name: "sdl_settexturealphamodfloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settexturealphamodfloat/"
description: "SDL_SetTextureAlphaModFloat – Set an additional alpha value multiplied into render copy operations."
---

<p>SDL_SetTextureAlphaModFloat – Set an additional alpha value multiplied into render copy operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetTextureAlphaModFloat(SDL_Texture *texture, float alpha);</code></pre><h2>DESCRIPTION</h2>
<p>When this texture is rendered, during the copy operation the source alpha value is modulated by this alpha value according to the following formula:</p>
<p><b>srcA = srcA * alpha</b></p>
<p>Alpha modulation is not always supported by the renderer; it will return false if alpha modulation is not supported.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to update.</dd> 
<dt><i>alpha</i></dt> 
<dd>the source alpha value multiplied into copy operations.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTextureAlphaModFloat</b>(3), <b>SDL_SetTextureAlphaMod</b>(3), <b>SDL_SetTextureColorModFloat</b>(3)</p>
