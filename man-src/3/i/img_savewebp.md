---
title: "IMG_SaveWEBP(3)"
name: "img_savewebp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_savewebp/"
description: "IMG_SaveWEBP – Save an SDL_Surface into a WEBP image file."
---

<p>IMG_SaveWEBP – Save an SDL_Surface into a WEBP image file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_SaveWEBP(SDL_Surface *surface, const char *file, float quality);</code></pre><h2>DESCRIPTION</h2>
<p>If the file already exists, it will be overwritten.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the SDL surface to save.</dd> 
<dt><i>file</i></dt> 
<dd>path on the filesystem to write the new file to.</dd> 
<dt><i>quality</i></dt> 
<dd>between 0 and 100. For lossy, 0 gives the smallest size and 100 the largest. For lossless, this parameter is the amount of effort put into the compression: 0 is the fastest but gives larger files compared to the slowest, but best, 100.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_SaveWEBP_IO</b>(3)</p>
