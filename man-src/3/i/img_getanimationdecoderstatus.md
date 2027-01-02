---
title: "IMG_GetAnimationDecoderStatus(3)"
name: "img_getanimationdecoderstatus"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_getanimationdecoderstatus/"
description: "IMG_GetAnimationDecoderStatus – Get the decoder status indicating the current state of the decoder."
---

<p>IMG_GetAnimationDecoderStatus – Get the decoder status indicating the current state of the decoder.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
IMG_AnimationDecoderStatus IMG_GetAnimationDecoderStatus(IMG_AnimationDecoder *decoder);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>decoder</i></dt> 
<dd>the decoder to get the status of.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the status of the underlying decoder, or <b>IMG_DECODER_STATUS_INVALID</b> if the given decoder is invalid.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_GetAnimationDecoderFrame</b>(3)</p>
