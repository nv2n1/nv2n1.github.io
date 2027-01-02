---
title: "IMG_LoadGPUTextureTyped_IO(3)"
name: "img_loadgputexturetyped_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_loadgputexturetyped_io/"
description: "IMG_LoadGPUTextureTyped_IO – Load an image from an SDL data source into a GPU texture."
---

<p>IMG_LoadGPUTextureTyped_IO – Load an image from an SDL data source into a GPU texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_GPUTexture * IMG_LoadGPUTextureTyped_IO(SDL_GPUDevice *device, SDL_GPUCopyPass *copy_pass, SDL_IOStream *src, bool closeio, const char *type, int *width, int *height);</code></pre><h2>DESCRIPTION</h2>
<p>An SDL_GPUTexture represents an image in GPU memory, usable by SDL's GPU API. Regardless of the source format of the image, this function will create a GPU texture with the format SDL_GPU_TEXTUREFORMAT_R8G8B8A8_UNORM with no mip levels. It can be bound as a sampled texture from a graphics or compute pipeline and as a a readonly storage texture in a compute pipeline.</p>
<p>If <b>closeio</b> is true, <b>src</b> will be closed before returning, whether this function succeeds or not. SDL_image reads everything it needs from <b>src</b> during this call in any case.</p>
<p>Even though this function accepts a file type, SDL_image may still try other decoders that are capable of detecting file type from the contents of the image data, but may rely on the caller-provided type string for formats that it cannot autodetect. If <b>type</b> is NULL, SDL_image will rely solely on its ability to guess the format.</p>
<p>There is a separate function to read files from disk without having to deal with SDL_IOStream: <b></b>`<b>IMG_LoadGPUTexture</b>(device, copy_pass, &quot;filename.jpg&quot;, width, height) will call this function and manage those details for you, determining the file type from the filename's extension.</p>
<p>There is also <b>IMG_LoadGPUTexture_IO</b>(), which is equivalent to this function except that it will rely on SDL_image to determine what type of data it is loading, much like passing a NULL for type.</p>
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
<dt><i>type</i></dt> 
<dd>a filename extension that represent this data (&quot;BMP&quot;, &quot;GIF&quot;, &quot;PNG&quot;, etc).</dd> 
<dt><i>width</i></dt> 
<dd>a pointer filled in with the width of the GPU texture. may be NULL.</dd> 
<dt><i>height</i></dt> 
<dd>a pointer filled in with the width of the GPU texture. may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new GPU texture, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_LoadGPUTexture</b>(3), <b>IMG_LoadGPUTexture_IO</b>(3)</p>
