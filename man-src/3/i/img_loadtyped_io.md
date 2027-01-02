---
title: "IMG_LoadTyped_IO(3)"
name: "img_loadtyped_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_loadtyped_io/"
description: "IMG_LoadTyped_IO – Load an image from an SDL data source into a software surface."
---

<p>IMG_LoadTyped_IO – Load an image from an SDL data source into a software surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_Surface * IMG_LoadTyped_IO(SDL_IOStream *src, bool closeio, const char *type);</code></pre><h2>DESCRIPTION</h2>
<p>An SDL_Surface is a buffer of pixels in memory accessible by the CPU. Use this if you plan to hand the data to something else or manipulate it further in code.</p>
<p>There are no guarantees about what format the new SDL_Surface data will be; in many cases, SDL_image will attempt to supply a surface that exactly matches the provided image, but in others it might have to convert (either because the image is in a format that SDL doesn't directly support or because it's compressed data that could reasonably uncompress to various formats and SDL_image had to pick one). You can inspect an SDL_Surface for its specifics, and use SDL_ConvertSurface to then migrate to any supported format.</p>
<p>If the image format supports a transparent pixel, SDL will set the colorkey for the surface. You can enable RLE acceleration on the surface afterwards by calling: SDL_SetSurfaceColorKey(image, SDL_RLEACCEL, image-&gt;format-&gt;colorkey);</p>
<p>If <b>closeio</b> is true, <b>src</b> will be closed before returning, whether this function succeeds or not. SDL_image reads everything it needs from <b>src</b> during this call in any case.</p>
<p>Even though this function accepts a file type, SDL_image may still try other decoders that are capable of detecting file type from the contents of the image data, but may rely on the caller-provided type string for formats that it cannot autodetect. If <b>type</b> is NULL, SDL_image will rely solely on its ability to guess the format.</p>
<p>There is a separate function to read files from disk without having to deal with SDL_IOStream: <b>IMG_Load(&quot;filename.jpg&quot;)</b> will call this function and manage those details for you, determining the file type from the filename's extension.</p>
<p>There is also <b>IMG_Load_IO</b>(), which is equivalent to this function except that it will rely on SDL_image to determine what type of data it is loading, much like passing a NULL for type.</p>
<p>If you are using SDL's 2D rendering API, there is an equivalent call to load images directly into an SDL_Texture for use by the GPU without using a software surface: call <b>IMG_LoadTextureTyped_IO</b>() instead.</p>
<p>When done with the returned surface, the app should dispose of it with a call to SDL_DestroySurface().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>an SDL_IOStream that data will be read from.</dd> 
<dt><i>closeio</i></dt> 
<dd>true to close/free the SDL_IOStream before returning, false to leave it open.</dd> 
<dt><i>type</i></dt> 
<dd>a filename extension that represent this data (&quot;BMP&quot;, &quot;GIF&quot;, &quot;PNG&quot;, etc).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new SDL surface, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_Load</b>(3), <b>IMG_Load_IO</b>(3)</p>
