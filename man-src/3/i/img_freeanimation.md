---
title: "IMG_FreeAnimation(3)"
name: "img_freeanimation"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_freeanimation/"
description: "IMG_FreeAnimation – Dispose of an IMG_Animation and free its resources."
---

<p>IMG_FreeAnimation – Dispose of an <b>IMG_Animation</b> and free its resources.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
void IMG_FreeAnimation(IMG_Animation *anim);</code></pre><h2>DESCRIPTION</h2>
<p>The provided <b>anim</b> pointer is not valid once this call returns.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>anim</i></dt> 
<dd> <p><b>IMG_Animation</b> to dispose of.</p> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_LoadAnimation</b>(3), <b>IMG_LoadAnimation_IO</b>(3), <b>IMG_LoadAnimationTyped_IO</b>(3), <b>IMG_LoadANIAnimation_IO</b>(3), <b>IMG_LoadAPNGAnimation_IO</b>(3), <b>IMG_LoadAVIFAnimation_IO</b>(3), <b>IMG_LoadGIFAnimation_IO</b>(3), <b>IMG_LoadWEBPAnimation_IO</b>(3)</p>
