---
title: "IMG_LoadTexture(3)"
name: "img_loadtexture"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_loadtexture/"
description: "IMG_LoadTexture – Load an image from a filesystem path into a texture."
---

<p>IMG_LoadTexture – Load an image from a filesystem path into a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_Texture * IMG_LoadTexture(SDL_Renderer *renderer, const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>An SDL_Texture represents an image in GPU memory, usable by SDL's 2D Render API. This can be significantly more efficient than using a CPU-bound SDL_Surface if you don't need to manipulate the image directly after loading it.</p>
<p>If the loaded image has transparency or a colorkey, a texture with an alpha channel will be created. Otherwise, SDL_image will attempt to create an SDL_Texture in the most format that most reasonably represents the image data (but in many cases, this will just end up being 32-bit RGB or 32-bit RGBA).</p>
<p>There is a separate function to read files from an SDL_IOStream, if you need an i/o abstraction to provide data from anywhere instead of a simple filesystem read; that function is <b>IMG_LoadTexture_IO</b>().</p>
<p>If you would rather decode an image to an SDL_Surface (a buffer of pixels in CPU memory), call <b>IMG_Load</b>() instead.</p>
<p>When done with the returned texture, the app should dispose of it with a call to SDL_DestroyTexture().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the SDL_Renderer to use to create the texture.</dd> 
<dt><i>file</i></dt> 
<dd>a path on the filesystem to load an image from.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new texture, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_LoadTextureTyped_IO</b>(3), <b>IMG_LoadTexture_IO</b>(3)</p>
