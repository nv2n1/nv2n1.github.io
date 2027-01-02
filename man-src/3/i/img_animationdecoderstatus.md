---
title: "IMG_AnimationDecoderStatus(3)"
name: "img_animationdecoderstatus"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_animationdecoderstatus/"
description: "IMG_AnimationDecoderStatus – An enum representing the status of an animation decoder."
---

<p>IMG_AnimationDecoderStatus – An enum representing the status of an animation decoder.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
typedef enum IMG_AnimationDecoderStatus
{
    IMG_DECODER_STATUS_INVALID = -1,    /**&lt; The decoder is invalid */
    IMG_DECODER_STATUS_OK,              /**&lt; The decoder is ready to decode the next frame */
    IMG_DECODER_STATUS_FAILED,          /**&lt; The decoder failed to decode a frame, call SDL_GetError() for more information. */
    IMG_DECODER_STATUS_COMPLETE         /**&lt; No more frames available */
} IMG_AnimationDecoderStatus;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL_image 3.4.0.</p>
