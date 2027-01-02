---
title: "IMG_CloseAnimationEncoder(3)"
name: "img_closeanimationencoder"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_closeanimationencoder/"
description: "IMG_CloseAnimationEncoder – Close an animation encoder, finishing any encoding."
---

<p>IMG_CloseAnimationEncoder – Close an animation encoder, finishing any encoding.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_CloseAnimationEncoder(IMG_AnimationEncoder *encoder);</code></pre><h2>DESCRIPTION</h2>
<p>Calling this function frees the animation encoder, and returns the final status of the encoding process.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>encoder</i></dt> 
<dd>the encoder to close.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimationEncoder</b>(3), <b>IMG_CreateAnimationEncoder_IO</b>(3), <b>IMG_CreateAnimationEncoderWithProperties</b>(3)</p>
