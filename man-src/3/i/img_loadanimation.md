---
title: "IMG_LoadAnimation(3)"
name: "img_loadanimation"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_loadanimation/"
description: "IMG_LoadAnimation – Load an animation from a file."
---

<p>IMG_LoadAnimation – Load an animation from a file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
IMG_Animation * IMG_LoadAnimation(const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>When done with the returned animation, the app should dispose of it with a call to <b>IMG_FreeAnimation</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>path on the filesystem containing an animated image.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>IMG_Animation</b>, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimatedCursor</b>(3), <b>IMG_LoadAnimation_IO</b>(3), <b>IMG_LoadAnimationTyped_IO</b>(3), <b>IMG_LoadANIAnimation_IO</b>(3), <b>IMG_LoadAPNGAnimation_IO</b>(3), <b>IMG_LoadAVIFAnimation_IO</b>(3), <b>IMG_LoadGIFAnimation_IO</b>(3), <b>IMG_LoadWEBPAnimation_IO</b>(3), <b>IMG_FreeAnimation</b>(3)</p>
