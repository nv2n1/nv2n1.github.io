---
title: "SDL_SetTextureColorModFloat(3)"
name: "sdl_settexturecolormodfloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settexturecolormodfloat/"
description: "SDL_SetTextureColorModFloat – Set an additional color value multiplied into render copy operations."
---

<p>SDL_SetTextureColorModFloat – Set an additional color value multiplied into render copy operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetTextureColorModFloat(SDL_Texture *texture, float r, float g, float b);</code></pre><h2>DESCRIPTION</h2>
<p>When this texture is rendered, during the copy operation each source color channel is modulated by the appropriate color value according to the following formula:</p>
<p><b>srcC = srcC * color</b></p>
<p>Color modulation is not always supported by the renderer; it will return false if color modulation is not supported.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to update.</dd> 
<dt><i>r</i></dt> 
<dd>the red color value multiplied into copy operations.</dd> 
<dt><i>g</i></dt> 
<dd>the green color value multiplied into copy operations.</dd> 
<dt><i>b</i></dt> 
<dd>the blue color value multiplied into copy operations.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTextureColorModFloat</b>(3), <b>SDL_SetTextureAlphaModFloat</b>(3), <b>SDL_SetTextureColorMod</b>(3)</p>
