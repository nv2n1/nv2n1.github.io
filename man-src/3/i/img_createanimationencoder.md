---
title: "IMG_CreateAnimationEncoder(3)"
name: "img_createanimationencoder"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_createanimationencoder/"
description: "IMG_CreateAnimationEncoder – Create an encoder to save a series of images to a file."
---

<p>IMG_CreateAnimationEncoder – Create an encoder to save a series of images to a file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
IMG_AnimationEncoder * IMG_CreateAnimationEncoder(const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>These animation types are currently supported:</p>
<p>• ANI</p>
<p>• APNG</p>
<p>• AVIFS</p>
<p>• GIF</p>
<p>• WEBP</p>
<p>The file type is determined from the file extension, e.g. &quot;file.webp&quot; will be encoded using WEBP.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>the file where the animation will be saved.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>IMG_AnimationEncoder</b>, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimationEncoder_IO</b>(3), <b>IMG_CreateAnimationEncoderWithProperties</b>(3), <b>IMG_AddAnimationEncoderFrame</b>(3), <b>IMG_CloseAnimationEncoder</b>(3)</p>
