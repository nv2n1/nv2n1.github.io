---
title: "IMG_CreateAnimationEncoder_IO(3)"
name: "img_createanimationencoder_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_createanimationencoder_io/"
description: "IMG_CreateAnimationEncoder_IO – Create an encoder to save a series of images to an IOStream."
---

<p>IMG_CreateAnimationEncoder_IO – Create an encoder to save a series of images to an IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
IMG_AnimationEncoder * IMG_CreateAnimationEncoder_IO(SDL_IOStream *dst, bool closeio, const char *type);</code></pre><h2>DESCRIPTION</h2>
<p>These animation types are currently supported:</p>
<p>• ANI</p>
<p>• APNG</p>
<p>• AVIFS</p>
<p>• GIF</p>
<p>• WEBP</p>
<p>If <b>closeio</b> is true, <b>dst</b> will be closed before returning if this function fails, or when the animation encoder is closed if this function succeeds.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>an SDL_IOStream that will be used to save the stream.</dd> 
<dt><i>closeio</i></dt> 
<dd>true to close the SDL_IOStream when done, false to leave it open.</dd> 
<dt><i>type</i></dt> 
<dd>a filename extension that represent this data (&quot;WEBP&quot;, etc).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>IMG_AnimationEncoder</b>, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimationEncoder</b>(3), <b>IMG_CreateAnimationEncoderWithProperties</b>(3), <b>IMG_AddAnimationEncoderFrame</b>(3), <b>IMG_CloseAnimationEncoder</b>(3)</p>
