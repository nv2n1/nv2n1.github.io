---
title: "IMG_isANI(3)"
name: "img_isani"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_isani/"
description: "IMG_isANI – Detect ANI animated cursor data on a readable/seekable SDL_IOStream."
---

<p>IMG_isANI – Detect ANI animated cursor data on a readable/seekable SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_isANI(SDL_IOStream *src);</code></pre><h2>DESCRIPTION</h2>
<p>This function attempts to determine if a file is a given filetype, reading the least amount possible from the SDL_IOStream (usually a few bytes).</p>
<p>There is no distinction made between &quot;not the filetype in question&quot; and basic i/o errors.</p>
<p>This function will always attempt to seek <b>src</b> back to where it started when this function was called, but it will not report any errors in doing so, but assuming seeking works, this means you can immediately use this with a different <b>IMG_isTYPE</b> function, or load the image without further seeking.</p>
<p>You do not need to call this function to load data; SDL_image can work to determine file type in many cases in its standard load functions.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>a seekable/readable SDL_IOStream to provide image data.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if this is ANI animated cursor data, false otherwise.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_isAVIF</b>(3), <b>IMG_isBMP</b>(3), <b>IMG_isCUR</b>(3), <b>IMG_isGIF</b>(3), <b>IMG_isICO</b>(3), <b>IMG_isJPG</b>(3), <b>IMG_isJXL</b>(3), <b>IMG_isLBM</b>(3), <b>IMG_isPCX</b>(3), <b>IMG_isPNG</b>(3), <b>IMG_isPNM</b>(3), <b>IMG_isQOI</b>(3), <b>IMG_isSVG</b>(3), <b>IMG_isTIF</b>(3), <b>IMG_isWEBP</b>(3), <b>IMG_isXCF</b>(3), <b>IMG_isXPM</b>(3), <b>IMG_isXV</b>(3)</p>
