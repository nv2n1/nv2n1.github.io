---
title: "IMG_AddAnimationEncoderFrame(3)"
name: "img_addanimationencoderframe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_addanimationencoderframe/"
description: "IMG_AddAnimationEncoderFrame – Add a frame to an animation encoder."
---

<p>IMG_AddAnimationEncoderFrame – Add a frame to an animation encoder.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_AddAnimationEncoderFrame(IMG_AnimationEncoder *encoder, SDL_Surface *surface, Uint64 duration);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>encoder</i></dt> 
<dd>the receiving images.</dd> 
<dt><i>surface</i></dt> 
<dd>the surface to add as the next frame in the animation.</dd> 
<dt><i>duration</i></dt> 
<dd>the duration of the frame, usually in milliseconds but can be other units if the <b>IMG_PROP_ANIMATION_ENCODER_CREATE_TIMEBASE_DENOMINATOR_NUMBER</b> property is set when creating the encoder.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimationEncoder</b>(3), <b>IMG_CreateAnimationEncoder_IO</b>(3), <b>IMG_CreateAnimationEncoderWithProperties</b>(3), <b>IMG_CloseAnimationEncoder</b>(3)</p>
