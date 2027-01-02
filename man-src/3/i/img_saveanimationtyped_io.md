---
title: "IMG_SaveAnimationTyped_IO(3)"
name: "img_saveanimationtyped_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_saveanimationtyped_io/"
description: "IMG_SaveAnimationTyped_IO – Save an animation to an SDL_IOStream."
---

<p>IMG_SaveAnimationTyped_IO – Save an animation to an SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_SaveAnimationTyped_IO(IMG_Animation *anim, SDL_IOStream *dst, bool closeio, const char *type);</code></pre><h2>DESCRIPTION</h2>
<p>If you just want to save to a filename, you can use <b>IMG_SaveAnimation</b>() instead.</p>
<p>If <b>closeio</b> is true, <b>dst</b> will be closed before returning, whether this function succeeds or not.</p>
<p>For formats that accept a quality, a default quality of 90 will be used.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>anim</i></dt> 
<dd>the animation to save.</dd> 
<dt><i>dst</i></dt> 
<dd>an SDL_IOStream that data will be written to.</dd> 
<dt><i>closeio</i></dt> 
<dd>true to close/free the SDL_IOStream before returning, false to leave it open.</dd> 
<dt><i>type</i></dt> 
<dd>a filename extension that represent this data (&quot;GIF&quot;, etc).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_SaveAnimation</b>(3), <b>IMG_SaveANIAnimation_IO</b>(3), <b>IMG_SaveAPNGAnimation_IO</b>(3), <b>IMG_SaveAVIFAnimation_IO</b>(3), <b>IMG_SaveGIFAnimation_IO</b>(3), <b>IMG_SaveWEBPAnimation_IO</b>(3)</p>
