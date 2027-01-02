---
title: "IMG_SaveAnimation(3)"
name: "img_saveanimation"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_saveanimation/"
description: "IMG_SaveAnimation – Save an animation to a file."
---

<p>IMG_SaveAnimation – Save an animation to a file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_SaveAnimation(IMG_Animation *anim, const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>For formats that accept a quality, a default quality of 90 will be used.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>anim</i></dt> 
<dd>the animation to save.</dd> 
<dt><i>file</i></dt> 
<dd>path on the filesystem containing an animated image.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_SaveAnimationTyped_IO</b>(3), <b>IMG_SaveANIAnimation_IO</b>(3), <b>IMG_SaveAPNGAnimation_IO</b>(3), <b>IMG_SaveAVIFAnimation_IO</b>(3), <b>IMG_SaveGIFAnimation_IO</b>(3), <b>IMG_SaveWEBPAnimation_IO</b>(3)</p>
