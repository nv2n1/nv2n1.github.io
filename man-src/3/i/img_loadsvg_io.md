---
title: "IMG_LoadSVG_IO(3)"
name: "img_loadsvg_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_loadsvg_io/"
description: "IMG_LoadSVG_IO – Load a SVG image directly."
---

<p>IMG_LoadSVG_IO – Load a SVG image directly.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_Surface * IMG_LoadSVG_IO(SDL_IOStream *src);</code></pre><h2>DESCRIPTION</h2>
<p>If you know you definitely have a SVG image, you can call this function, which will skip SDL_image's file format detection routines. Generally it's better to use the abstract interfaces; also, there is only an SDL_IOStream interface available here.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>an SDL_IOStream to load image data from.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns SDL surface, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_LoadAVIF_IO</b>(3), <b>IMG_LoadBMP_IO</b>(3), <b>IMG_LoadCUR_IO</b>(3), <b>IMG_LoadGIF_IO</b>(3), <b>IMG_LoadICO_IO</b>(3), <b>IMG_LoadJPG_IO</b>(3), <b>IMG_LoadJXL_IO</b>(3), <b>IMG_LoadLBM_IO</b>(3), <b>IMG_LoadPCX_IO</b>(3), <b>IMG_LoadPNG_IO</b>(3), <b>IMG_LoadPNM_IO</b>(3), <b>IMG_LoadQOI_IO</b>(3), <b>IMG_LoadSizedSVG_IO</b>(3), <b>IMG_LoadTGA_IO</b>(3), <b>IMG_LoadTIF_IO</b>(3), <b>IMG_LoadWEBP_IO</b>(3), <b>IMG_LoadXCF_IO</b>(3), <b>IMG_LoadXPM_IO</b>(3), <b>IMG_LoadXV_IO</b>(3)</p>
