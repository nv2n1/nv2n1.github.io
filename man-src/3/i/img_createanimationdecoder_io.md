---
title: "IMG_CreateAnimationDecoder_IO(3)"
name: "img_createanimationdecoder_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_createanimationdecoder_io/"
description: "IMG_CreateAnimationDecoder_IO – Create a decoder to read a series of images from an IOStream."
---

<p>IMG_CreateAnimationDecoder_IO – Create a decoder to read a series of images from an IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
IMG_AnimationDecoder * IMG_CreateAnimationDecoder_IO(SDL_IOStream *src, bool closeio, const char *type);</code></pre><h2>DESCRIPTION</h2>
<p>These animation types are currently supported:</p>
<p>• ANI</p>
<p>• APNG</p>
<p>• AVIFS</p>
<p>• GIF</p>
<p>• WEBP</p>
<p>If <b>closeio</b> is true, <b>src</b> will be closed before returning if this function fails, or when the animation decoder is closed if this function succeeds.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>an SDL_IOStream containing a series of images.</dd> 
<dt><i>closeio</i></dt> 
<dd>true to close the SDL_IOStream when done, false to leave it open.</dd> 
<dt><i>type</i></dt> 
<dd>a filename extension that represent this data (&quot;WEBP&quot;, etc).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>IMG_AnimationDecoder</b>, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimationDecoder</b>(3), <b>IMG_CreateAnimationDecoderWithProperties</b>(3), <b>IMG_GetAnimationDecoderFrame</b>(3), <b>IMG_ResetAnimationDecoder</b>(3), <b>IMG_CloseAnimationDecoder</b>(3)</p>
