---
title: "IMG_ResetAnimationDecoder(3)"
name: "img_resetanimationdecoder"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_resetanimationdecoder/"
description: "IMG_ResetAnimationDecoder – Reset an animation decoder."
---

<p>IMG_ResetAnimationDecoder – Reset an animation decoder.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_ResetAnimationDecoder(IMG_AnimationDecoder *decoder);</code></pre><h2>DESCRIPTION</h2>
<p>Calling this function resets the animation decoder, allowing it to start from the beginning again. This is useful if you want to decode the frame sequence again without creating a new decoder.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>decoder</i></dt> 
<dd>the decoder to reset.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimationDecoder</b>(3), <b>IMG_CreateAnimationDecoder_IO</b>(3), <b>IMG_CreateAnimationDecoderWithProperties</b>(3), <b>IMG_GetAnimationDecoderFrame</b>(3), <b>IMG_CloseAnimationDecoder</b>(3)</p>
