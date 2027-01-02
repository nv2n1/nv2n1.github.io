---
title: "IMG_SaveTyped_IO(3)"
name: "img_savetyped_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_savetyped_io/"
description: "IMG_SaveTyped_IO – Save an SDL_Surface into formatted image data, via an SDL_IOStream."
---

<p>IMG_SaveTyped_IO – Save an SDL_Surface into formatted image data, via an SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_SaveTyped_IO(SDL_Surface *surface, SDL_IOStream *dst, bool closeio, const char *type);</code></pre><h2>DESCRIPTION</h2>
<p>If you just want to save to a filename, you can use <b>IMG_Save</b>() instead.</p>
<p>If <b>closeio</b> is true, <b>dst</b> will be closed before returning, whether this function succeeds or not.</p>
<p>For formats that accept a quality, a default quality of 90 will be used.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the SDL surface to save.</dd> 
<dt><i>dst</i></dt> 
<dd>the SDL_IOStream to save the image data to.</dd> 
<dt><i>closeio</i></dt> 
<dd>true to close/free the SDL_IOStream before returning, false to leave it open.</dd> 
<dt><i>type</i></dt> 
<dd>a filename extension that represent this data (&quot;BMP&quot;, &quot;GIF&quot;, &quot;PNG&quot;, etc).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_Save</b>(3), <b>IMG_SaveAVIF_IO</b>(3), <b>IMG_SaveBMP_IO</b>(3), <b>IMG_SaveCUR_IO</b>(3), <b>IMG_SaveGIF_IO</b>(3), <b>IMG_SaveICO_IO</b>(3), <b>IMG_SaveJPG_IO</b>(3), <b>IMG_SavePNG_IO</b>(3), <b>IMG_SaveTGA_IO</b>(3), <b>IMG_SaveWEBP_IO</b>(3)</p>
