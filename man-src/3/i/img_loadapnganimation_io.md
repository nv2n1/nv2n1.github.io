---
title: "IMG_LoadAPNGAnimation_IO(3)"
name: "img_loadapnganimation_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_loadapnganimation_io/"
description: "IMG_LoadAPNGAnimation_IO – Load an APNG animation directly from an SDL_IOStream."
---

<p>IMG_LoadAPNGAnimation_IO – Load an APNG animation directly from an SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
IMG_Animation* IMG_LoadAPNGAnimation_IO(SDL_IOStream *src);</code></pre><h2>DESCRIPTION</h2>
<p>If you know you definitely have an APNG image, you can call this function, which will skip SDL_image's file format detection routines. Generally, it's better to use the abstract interfaces; also, there is only an SDL_IOStream interface available here.</p>
<p>When done with the returned animation, the app should dispose of it with a call to <b>IMG_FreeAnimation</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>an SDL_IOStream from which data will be read.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>IMG_Animation</b>, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_isPNG</b>(3), <b>IMG_LoadAnimation</b>(3), <b>IMG_LoadAnimation_IO</b>(3), <b>IMG_LoadAnimationTyped_IO</b>(3), <b>IMG_LoadANIAnimation_IO</b>(3), <b>IMG_LoadAVIFAnimation_IO</b>(3), <b>IMG_LoadGIFAnimation_IO</b>(3), <b>IMG_LoadWEBPAnimation_IO</b>(3), <b>IMG_FreeAnimation</b>(3)</p>
