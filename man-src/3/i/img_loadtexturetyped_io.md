---
title: "IMG_LoadTextureTyped_IO(3)"
name: "img_loadtexturetyped_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_loadtexturetyped_io/"
description: "IMG_LoadTextureTyped_IO – Load an image from an SDL data source into a texture."
---

<p>IMG_LoadTextureTyped_IO – Load an image from an SDL data source into a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_Texture * IMG_LoadTextureTyped_IO(SDL_Renderer *renderer, SDL_IOStream *src, bool closeio, const char *type);</code></pre><h2>DESCRIPTION</h2>
<p>An SDL_Texture represents an image in GPU memory, usable by SDL's 2D Render API. This can be significantly more efficient than using a CPU-bound SDL_Surface if you don't need to manipulate the image directly after loading it.</p>
<p>If the loaded image has transparency or a colorkey, a texture with an alpha channel will be created. Otherwise, SDL_image will attempt to create an SDL_Texture in the most format that most reasonably represents the image data (but in many cases, this will just end up being 32-bit RGB or 32-bit RGBA).</p>
<p>If <b>closeio</b> is true, <b>src</b> will be closed before returning, whether this function succeeds or not. SDL_image reads everything it needs from <b>src</b> during this call in any case.</p>
<p>Even though this function accepts a file type, SDL_image may still try other decoders that are capable of detecting file type from the contents of the image data, but may rely on the caller-provided type string for formats that it cannot autodetect. If <b>type</b> is NULL, SDL_image will rely solely on its ability to guess the format.</p>
<p>There is a separate function to read files from disk without having to deal with SDL_IOStream: <b>IMG_LoadTexture(&quot;filename.jpg&quot;)</b> will call this function and manage those details for you, determining the file type from the filename's extension.</p>
<p>There is also <b>IMG_LoadTexture_IO</b>(), which is equivalent to this function except that it will rely on SDL_image to determine what type of data it is loading, much like passing a NULL for type.</p>
<p>If you would rather decode an image to an SDL_Surface (a buffer of pixels in CPU memory), call <b>IMG_LoadTyped_IO</b>() instead.</p>
<p>When done with the returned texture, the app should dispose of it with a call to SDL_DestroyTexture().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the SDL_Renderer to use to create the texture.</dd> 
<dt><i>src</i></dt> 
<dd>an SDL_IOStream that data will be read from.</dd> 
<dt><i>closeio</i></dt> 
<dd>true to close/free the SDL_IOStream before returning, false to leave it open.</dd> 
<dt><i>type</i></dt> 
<dd>a filename extension that represent this data (&quot;BMP&quot;, &quot;GIF&quot;, &quot;PNG&quot;, etc).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new texture, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_LoadTexture</b>(3), <b>IMG_LoadTexture_IO</b>(3)</p>
