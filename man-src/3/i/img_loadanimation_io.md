---
title: "IMG_LoadAnimation_IO(3)"
name: "img_loadanimation_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_loadanimation_io/"
description: "IMG_LoadAnimation_IO – Load an animation from an SDL_IOStream."
---

<p>IMG_LoadAnimation_IO – Load an animation from an SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
IMG_Animation * IMG_LoadAnimation_IO(SDL_IOStream *src, bool closeio);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>closeio</b> is true, <b>src</b> will be closed before returning, whether this function succeeds or not. SDL_image reads everything it needs from <b>src</b> during this call in any case.</p>
<p>When done with the returned animation, the app should dispose of it with a call to <b>IMG_FreeAnimation</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>an SDL_IOStream that data will be read from.</dd> 
<dt><i>closeio</i></dt> 
<dd>true to close/free the SDL_IOStream before returning, false to leave it open.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>IMG_Animation</b>, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimatedCursor</b>(3), <b>IMG_LoadAnimation</b>(3), <b>IMG_LoadAnimationTyped_IO</b>(3), <b>IMG_LoadANIAnimation_IO</b>(3), <b>IMG_LoadAPNGAnimation_IO</b>(3), <b>IMG_LoadAVIFAnimation_IO</b>(3), <b>IMG_LoadGIFAnimation_IO</b>(3), <b>IMG_LoadWEBPAnimation_IO</b>(3), <b>IMG_FreeAnimation</b>(3)</p>
