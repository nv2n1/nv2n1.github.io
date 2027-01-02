---
title: "IMG_LoadGPUTexture_IO(3)"
name: "img_loadgputexture_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_loadgputexture_io/"
description: "IMG_LoadGPUTexture_IO – Load an image from an SDL data source into a GPU texture."
---

<p>IMG_LoadGPUTexture_IO – Load an image from an SDL data source into a GPU texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_GPUTexture * IMG_LoadGPUTexture_IO(SDL_GPUDevice *device, SDL_GPUCopyPass *copy_pass, SDL_IOStream *src, bool closeio, int *width, int *height);</code></pre><h2>DESCRIPTION</h2>
<p>An SDL_GPUTexture represents an image in GPU memory, usable by SDL's GPU API. Regardless of the source format of the image, this function will create a GPU texture with the format SDL_GPU_TEXTUREFORMAT_R8G8B8A8_UNORM with no mip levels. It can be bound as a sampled texture from a graphics or compute pipeline and as a a readonly storage texture in a compute pipeline.</p>
<p>If <b>closeio</b> is true, <b>src</b> will be closed before returning, whether this function succeeds or not. SDL_image reads everything it needs from <b>src</b> during this call in any case.</p>
<p>There is a separate function to read files from disk without having to deal with SDL_IOStream: <b></b>`<b>IMG_LoadGPUTexture</b>(device, copy_pass, &quot;filename.jpg&quot;, width, height) will call this function and manage those details for you, determining the file type from the filename's extension.</p>
<p>There is also <b>IMG_LoadGPUTextureTyped_IO</b>(), which is equivalent to this function except a file extension (like &quot;BMP&quot;, &quot;JPG&quot;, etc) can be specified, in case SDL_image cannot autodetect the file format.</p>
<p>When done with the returned texture, the app should dispose of it with a call to SDL_ReleaseGPUTexture().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>the SDL_GPUDevice to use to create the GPU texture.</dd> 
<dt><i>copy_pass</i></dt> 
<dd>the SDL_GPUCopyPass to use to upload the loaded image to the GPU texture.</dd> 
<dt><i>src</i></dt> 
<dd>an SDL_IOStream that data will be read from.</dd> 
<dt><i>closeio</i></dt> 
<dd>true to close/free the SDL_IOStream before returning, false to leave it open.</dd> 
<dt><i>width</i></dt> 
<dd>a pointer filled in with the width of the GPU texture. may be NULL.</dd> 
<dt><i>height</i></dt> 
<dd>a pointer filled in with the width of the GPU texture. may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new GPU texture, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_LoadGPUTexture</b>(3), <b>IMG_LoadGPUTextureTyped_IO</b>(3)</p>
