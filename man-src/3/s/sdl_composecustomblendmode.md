---
title: "SDL_ComposeCustomBlendMode(3)"
name: "sdl_composecustomblendmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_composecustomblendmode/"
description: "SDL_ComposeCustomBlendMode – Compose a custom blend mode for renderers."
---

<p>SDL_ComposeCustomBlendMode – Compose a custom blend mode for renderers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_blendmode.h&gt;
SDL_BlendMode SDL_ComposeCustomBlendMode(SDL_BlendFactor srcColorFactor,
                                     SDL_BlendFactor dstColorFactor,
                                     SDL_BlendOperation colorOperation,
                                     SDL_BlendFactor srcAlphaFactor,
                                     SDL_BlendFactor dstAlphaFactor,
                                     SDL_BlendOperation alphaOperation);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>SDL_SetRenderDrawBlendMode</b> and <b>SDL_SetTextureBlendMode</b> accept the <b>SDL_BlendMode</b> returned by this function if the renderer supports it.</p>
<p>A blend mode controls how the pixels from a drawing operation (source) get combined with the pixels from the render target (destination). First, the components of the source and destination pixels get multiplied with their blend factors. Then, the blend operation takes the two products and calculates the result that will get stored in the render target.</p>
<p>Expressed in pseudocode, it would look like this:</p>

<dl> 
 
<dd> <pre>dstRGB = colorOperation(srcRGB * srcColorFactor, dstRGB * dstColorFactor);
dstA = alphaOperation(srcA * srcAlphaFactor, dstA * dstAlphaFactor);
    </pre> </dd>
</dl>
<p>Where the functions <b>colorOperation(src, dst)</b> and <b>alphaOperation(src, dst)</b> can return one of the following:</p>
<p>• <b>src + dst</b></p>
<p>• <b>src - dst</b></p>
<p>• <b>dst - src</b></p>
<p>• <b>min(src, dst)</b></p>
<p>• <b>max(src, dst)</b></p>
<p>The red, green, and blue components are always multiplied with the first, second, and third components of the <b>SDL_BlendFactor</b>, respectively. The fourth component is not used.</p>
<p>The alpha component is always multiplied with the fourth component of the <b>SDL_BlendFactor</b>. The other components are not used in the alpha calculation.</p>
<p>Support for these blend modes varies for each renderer. To check if a specific <b>SDL_BlendMode</b> is supported, create a renderer and pass it to either <b>SDL_SetRenderDrawBlendMode</b> or <b>SDL_SetTextureBlendMode</b>. They will return with an error if the blend mode is not supported.</p>
<p>This list describes the support of custom blend modes for each renderer. All renderers support the four blend modes listed in the <b>SDL_BlendMode</b> enumeration.</p>
<p>• <b>direct3d</b>: Supports all operations with all factors. However, some factors produce unexpected results with <b>SDL_BLENDOPERATION_MINIMUM</b> and <b>SDL_BLENDOPERATION_MAXIMUM</b>.</p>
<p>• <b>direct3d11</b>: Same as Direct3D 9.</p>
<p>• <b>opengl</b>: Supports the <b>SDL_BLENDOPERATION_ADD</b> operation with all factors. OpenGL versions 1.1, 1.2, and 1.3 do not work correctly here.</p>
<p>• <b>opengles2</b>: Supports the <b>SDL_BLENDOPERATION_ADD</b>, <b>SDL_BLENDOPERATION_SUBTRACT</b>, <b>SDL_BLENDOPERATION_REV_SUBTRACT</b> operations with all factors.</p>
<p>• <b>psp</b>: No custom blend mode support.</p>
<p>• <b>software</b>: No custom blend mode support.</p>
<p>Some renderers do not provide an alpha component for the default render target. The <b>SDL_BLENDFACTOR_DST_ALPHA</b> and <b>SDL_BLENDFACTOR_ONE_MINUS_DST_ALPHA</b> factors do not have an effect in this case.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>srcColorFactor</i></dt> 
<dd>the <b>SDL_BlendFactor</b> applied to the red, green, and blue components of the source pixels.</dd> 
<dt><i>dstColorFactor</i></dt> 
<dd>the <b>SDL_BlendFactor</b> applied to the red, green, and blue components of the destination pixels.</dd> 
<dt><i>colorOperation</i></dt> 
<dd>the <b>SDL_BlendOperation</b> used to combine the red, green, and blue components of the source and destination pixels.</dd> 
<dt><i>srcAlphaFactor</i></dt> 
<dd>the <b>SDL_BlendFactor</b> applied to the alpha component of the source pixels.</dd> 
<dt><i>dstAlphaFactor</i></dt> 
<dd>the <b>SDL_BlendFactor</b> applied to the alpha component of the destination pixels.</dd> 
<dt><i>alphaOperation</i></dt> 
<dd>the <b>SDL_BlendOperation</b> used to combine the alpha component of the source and destination pixels.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_BlendMode</b> that represents the chosen factors and operations.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetRenderDrawBlendMode</b>(3), <b>SDL_GetRenderDrawBlendMode</b>(3), <b>SDL_SetTextureBlendMode</b>(3), <b>SDL_GetTextureBlendMode</b>(3)</p>
