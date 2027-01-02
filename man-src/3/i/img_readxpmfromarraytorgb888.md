---
title: "IMG_ReadXPMFromArrayToRGB888(3)"
name: "img_readxpmfromarraytorgb888"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_readxpmfromarraytorgb888/"
description: "IMG_ReadXPMFromArrayToRGB888 – Load an XPM image from a memory array."
---

<p>IMG_ReadXPMFromArrayToRGB888 – Load an XPM image from a memory array.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_Surface * IMG_ReadXPMFromArrayToRGB888(char **xpm);</code></pre><h2>DESCRIPTION</h2>
<p>The returned surface will always be a 32-bit RGB surface. If you want 8-bit indexed colors (and the XPM data allows it), use <b>IMG_ReadXPMFromArray</b>() instead.</p>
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
<p><b>IMG_ReadXPMFromArray</b>(3)</p>
