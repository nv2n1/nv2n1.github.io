---
title: "IMG_SaveCUR(3)"
name: "img_savecur"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_savecur/"
description: "IMG_SaveCUR – Save an SDL_Surface into a CUR image file."
---

<p>IMG_SaveCUR – Save an SDL_Surface into a CUR image file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_SaveCUR(SDL_Surface *surface, const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>If the file already exists, it will be overwritten.</p>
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
<p><b>IMG_SaveCUR_IO</b>(3)</p>
