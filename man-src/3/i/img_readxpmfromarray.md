---
title: "IMG_ReadXPMFromArray(3)"
name: "img_readxpmfromarray"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_readxpmfromarray/"
description: "IMG_ReadXPMFromArray – Load an XPM image from a memory array."
---

<p>IMG_ReadXPMFromArray – Load an XPM image from a memory array.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_Surface * IMG_ReadXPMFromArray(char **xpm);</code></pre><h2>DESCRIPTION</h2>
<p>The returned surface will be an 8bpp indexed surface, if possible, otherwise it will be 32bpp. If you always want 32-bit data, use <b>IMG_ReadXPMFromArrayToRGB888</b>() instead.</p>
<p>When done with the returned surface, the app should dispose of it with a call to SDL_DestroySurface().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>xpm</i></dt> 
<dd>a null-terminated array of strings that comprise XPM data.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new SDL surface, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_ReadXPMFromArrayToRGB888</b>(3)</p>
