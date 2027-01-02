---
title: "IMG_SaveJPG_IO(3)"
name: "img_savejpg_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_savejpg_io/"
description: "IMG_SaveJPG_IO – Save an SDL_Surface into JPEG image data, via an SDL_IOStream."
---

<p>IMG_SaveJPG_IO – Save an SDL_Surface into JPEG image data, via an SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_SaveJPG_IO(SDL_Surface *surface, SDL_IOStream *dst, bool closeio, int quality);</code></pre><h2>DESCRIPTION</h2>
<p>If you just want to save to a filename, you can use <b>IMG_SaveJPG</b>() instead.</p>
<p>If <b>closeio</b> is true, <b>dst</b> will be closed before returning, whether this function succeeds or not.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the SDL surface to save.</dd> 
<dt><i>dst</i></dt> 
<dd>the SDL_IOStream to save the image data to.</dd> 
<dt><i>closeio</i></dt> 
<dd>true to close/free the SDL_IOStream before returning, false to leave it open.</dd> 
<dt><i>quality</i></dt> 
<dd>[0; 33] is Lowest quality, [34; 66] is Middle quality, [67; 100] is Highest quality.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_SaveJPG</b>(3)</p>
