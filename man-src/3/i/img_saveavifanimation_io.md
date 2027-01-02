---
title: "IMG_SaveAVIFAnimation_IO(3)"
name: "img_saveavifanimation_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_saveavifanimation_io/"
description: "IMG_SaveAVIFAnimation_IO – Save an animation in AVIF format to an SDL_IOStream."
---

<p>IMG_SaveAVIFAnimation_IO – Save an animation in AVIF format to an SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_SaveAVIFAnimation_IO(IMG_Animation *anim, SDL_IOStream *dst, bool closeio, int quality);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>closeio</b> is true, <b>dst</b> will be closed before returning, whether this function succeeds or not.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>anim</i></dt> 
<dd>the animation to save.</dd> 
<dt><i>dst</i></dt> 
<dd>an SDL_IOStream from which data will be written to.</dd> 
<dt><i>closeio</i></dt> 
<dd>true to close/free the SDL_IOStream before returning, false to leave it open.</dd> 
<dt><i>quality</i></dt> 
<dd>the desired quality, ranging between 0 (lowest) and 100 (highest).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_SaveAnimation</b>(3), <b>IMG_SaveAnimationTyped_IO</b>(3), <b>IMG_SaveANIAnimation_IO</b>(3), <b>IMG_SaveAPNGAnimation_IO</b>(3), <b>IMG_SaveGIFAnimation_IO</b>(3), <b>IMG_SaveWEBPAnimation_IO</b>(3)</p>
