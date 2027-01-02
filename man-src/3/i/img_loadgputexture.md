---
title: "IMG_LoadGPUTexture(3)"
name: "img_loadgputexture"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_loadgputexture/"
description: "IMG_LoadGPUTexture – Load an image from a filesystem path into a GPU texture."
---

<p>IMG_LoadGPUTexture – Load an image from a filesystem path into a GPU texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_GPUTexture * IMG_LoadGPUTexture(SDL_GPUDevice *device, SDL_GPUCopyPass *copy_pass, const char *file, int *width, int *height);</code></pre><h2>DESCRIPTION</h2>
<p>An SDL_GPUTexture represents an image in GPU memory, usable by SDL's GPU API. Regardless of the source format of the image, this function will create a GPU texture with the format SDL_GPU_TEXTUREFORMAT_R8G8B8A8_UNORM with no mip levels. It can be bound as a sampled texture from a graphics or compute pipeline and as a a readonly storage texture in a compute pipeline.</p>
<p>There is a separate function to read files from an SDL_IOStream, if you need an i/o abstraction to provide data from anywhere instead of a simple filesystem read; that function is <b>IMG_LoadGPUTexture_IO</b>().</p>
<p>When done with the returned texture, the app should dispose of it with a call to SDL_ReleaseGPUTexture().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>the SDL_GPUDevice to use to create the GPU texture.</dd> 
<dt><i>copy_pass</i></dt> 
<dd>the SDL_GPUCopyPass to use to upload the loaded image to the GPU texture.</dd> 
<dt><i>file</i></dt> 
<dd>a path on the filesystem to load an image from.</dd> 
<dt><i>width</i></dt> 
<dd>a pointer filled in with the width of the GPU texture. may be NULL.</dd> 
<dt><i>height</i></dt> 
<dd>a pointer filled in with the width of the GPU texture. may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new GPU texture, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_LoadGPUTextureTyped_IO</b>(3), <b>IMG_LoadGPUTexture_IO</b>(3)</p>
