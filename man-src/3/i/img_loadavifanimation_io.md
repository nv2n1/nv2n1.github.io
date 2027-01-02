---
title: "IMG_LoadAVIFAnimation_IO(3)"
name: "img_loadavifanimation_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_loadavifanimation_io/"
description: "IMG_LoadAVIFAnimation_IO – Load an AVIF animation directly from an SDL_IOStream."
---

<p>IMG_LoadAVIFAnimation_IO – Load an AVIF animation directly from an SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
IMG_Animation* IMG_LoadAVIFAnimation_IO(SDL_IOStream *src);</code></pre><h2>DESCRIPTION</h2>
<p>If you know you definitely have an AVIF animation, you can call this function, which will skip SDL_image's file format detection routines. Generally it's better to use the abstract interfaces; also, there is only an SDL_IOStream interface available here.</p>
<p>When done with the returned animation, the app should dispose of it with a call to <b>IMG_FreeAnimation</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>an SDL_IOStream that data will be read from.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>IMG_Animation</b>, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_isAVIF</b>(3), <b>IMG_LoadAnimation</b>(3), <b>IMG_LoadAnimation_IO</b>(3), <b>IMG_LoadAnimationTyped_IO</b>(3), <b>IMG_LoadANIAnimation_IO</b>(3), <b>IMG_LoadAPNGAnimation_IO</b>(3), <b>IMG_LoadGIFAnimation_IO</b>(3), <b>IMG_LoadWEBPAnimation_IO</b>(3), <b>IMG_FreeAnimation</b>(3)</p>
