---
title: "IMG_Save(3)"
name: "img_save"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_save/"
description: "IMG_Save – Save an SDL_Surface into an image file."
---

<p>IMG_Save – Save an SDL_Surface into an image file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_Save(SDL_Surface *surface, const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>If the file already exists, it will be overwritten.</p>
<p>For formats that accept a quality, a default quality of 90 will be used.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the SDL surface to save.</dd> 
<dt><i>file</i></dt> 
<dd>path on the filesystem to write new file to.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_SaveTyped_IO</b>(3), <b>IMG_SaveAVIF</b>(3), <b>IMG_SaveBMP</b>(3), <b>IMG_SaveCUR</b>(3), <b>IMG_SaveGIF</b>(3), <b>IMG_SaveICO</b>(3), <b>IMG_SaveJPG</b>(3), <b>IMG_SavePNG</b>(3), <b>IMG_SaveTGA</b>(3), <b>IMG_SaveWEBP</b>(3)</p>
