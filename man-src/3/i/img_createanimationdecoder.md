---
title: "IMG_CreateAnimationDecoder(3)"
name: "img_createanimationdecoder"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_createanimationdecoder/"
description: "IMG_CreateAnimationDecoder – Create a decoder to read a series of images from a file."
---

<p>IMG_CreateAnimationDecoder – Create a decoder to read a series of images from a file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
IMG_AnimationDecoder * IMG_CreateAnimationDecoder(const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>These animation types are currently supported:</p>
<p>• ANI</p>
<p>• APNG</p>
<p>• AVIFS</p>
<p>• GIF</p>
<p>• WEBP</p>
<p>The file type is determined from the file extension, e.g. &quot;file.webp&quot; will be decoded using WEBP.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>the file containing a series of images.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>IMG_AnimationDecoder</b>, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimationDecoder_IO</b>(3), <b>IMG_CreateAnimationDecoderWithProperties</b>(3), <b>IMG_GetAnimationDecoderFrame</b>(3), <b>IMG_ResetAnimationDecoder</b>(3), <b>IMG_CloseAnimationDecoder</b>(3)</p>
