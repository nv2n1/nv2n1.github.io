---
title: "IMG_GetAnimationDecoderFrame(3)"
name: "img_getanimationdecoderframe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_getanimationdecoderframe/"
description: "IMG_GetAnimationDecoderFrame – Get the next frame in an animation decoder."
---

<p>IMG_GetAnimationDecoderFrame – Get the next frame in an animation decoder.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_GetAnimationDecoderFrame(IMG_AnimationDecoder *decoder, SDL_Surface **frame, Uint64 *duration);</code></pre><h2>DESCRIPTION</h2>
<p>This function decodes the next frame in the animation decoder, returning it as an SDL_Surface. The returned surface should be freed with SDL_FreeSurface() when no longer needed.</p>
<p>If the animation decoder has no more frames or an error occurred while decoding the frame, this function returns false. In that case, please call SDL_GetError() for more information. If SDL_GetError() returns an empty string, that means there are no more available frames. If SDL_GetError() returns a valid string, that means the decoding failed.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>decoder</i></dt> 
<dd>the animation decoder.</dd> 
<dt><i>frame</i></dt> 
<dd>a pointer filled in with the SDL_Surface for the next frame in the animation.</dd> 
<dt><i>duration</i></dt> 
<dd>the duration of the frame, usually in milliseconds but can be other units if the <b>IMG_PROP_ANIMATION_DECODER_CREATE_TIMEBASE_DENOMINATOR_NUMBER</b> property is set when creating the decoder.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure and when no more frames are available; call <b>IMG_GetAnimationDecoderStatus</b>() or SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimationDecoder</b>(3), <b>IMG_CreateAnimationDecoder_IO</b>(3), <b>IMG_CreateAnimationDecoderWithProperties</b>(3), <b>IMG_GetAnimationDecoderStatus</b>(3), <b>IMG_ResetAnimationDecoder</b>(3), <b>IMG_CloseAnimationDecoder</b>(3)</p>
