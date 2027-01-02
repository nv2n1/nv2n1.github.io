---
title: "IMG_Load(3)"
name: "img_load"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_load/"
description: "IMG_Load – Load an image from a filesystem path into a software surface."
---

<p>IMG_Load – Load an image from a filesystem path into a software surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_Surface * IMG_Load(const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>An SDL_Surface is a buffer of pixels in memory accessible by the CPU. Use this if you plan to hand the data to something else or manipulate it further in code.</p>
<p>There are no guarantees about what format the new SDL_Surface data will be; in many cases, SDL_image will attempt to supply a surface that exactly matches the provided image, but in others it might have to convert (either because the image is in a format that SDL doesn't directly support or because it's compressed data that could reasonably uncompress to various formats and SDL_image had to pick one). You can inspect an SDL_Surface for its specifics, and use SDL_ConvertSurface to then migrate to any supported format.</p>
<p>If the image format supports a transparent pixel, SDL will set the colorkey for the surface. You can enable RLE acceleration on the surface afterwards by calling: SDL_SetSurfaceColorKey(image, SDL_RLEACCEL, image-&gt;format-&gt;colorkey);</p>
<p>There is a separate function to read files from an SDL_IOStream, if you need an i/o abstraction to provide data from anywhere instead of a simple filesystem read; that function is <b>IMG_Load_IO</b>().</p>
<p>If you are using SDL's 2D rendering API, there is an equivalent call to load images directly into an SDL_Texture for use by the GPU without using a software surface: call <b>IMG_LoadTexture</b>() instead.</p>
<p>When done with the returned surface, the app should dispose of it with a call to <br/> ⟨URL: ⟩ <br/> ().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>a path on the filesystem to load an image from.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new SDL surface, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_LoadTyped_IO</b>(3), <b>IMG_Load_IO</b>(3)</p>
