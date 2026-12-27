---
title: "SDL_CreateGPUTexture(3)"
name: "sdl_creategputexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_creategputexture/"
description: "SDL_CreateGPUTexture – Creates a texture object to be used in graphics or compute workflows."
---

<p>SDL_CreateGPUTexture – Creates a texture object to be used in graphics or compute workflows.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUTexture * SDL_CreateGPUTexture(
    SDL_GPUDevice *device,
    const SDL_GPUTextureCreateInfo *createinfo);</code></pre><h2>DESCRIPTION</h2>
<p>The contents of this texture are undefined until data is written to the texture, either via <b>SDL_UploadToGPUTexture</b> or by performing a render or compute pass with this texture as a target.</p>
<p>Note that certain combinations of usage flags are invalid. For example, a texture cannot have both the SAMPLER and GRAPHICS_STORAGE_READ flags.</p>
<p>If you request a sample count higher than the hardware supports, the implementation will automatically fall back to the highest available sample count.</p>
<p>There are optional properties that can be provided through <b>SDL_GPUTextureCreateInfo</b>'s <b>props</b>. These are the supported properties:</p>
<p>• <b>SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_R_FLOAT</b>: (Direct3D 12 only) if the texture usage is <b>SDL_GPU_TEXTUREUSAGE_COLOR_TARGET</b>, clear the texture to a color with this red intensity. Defaults to zero.</p>
<p>• <b>SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_G_FLOAT</b>: (Direct3D 12 only) if the texture usage is <b>SDL_GPU_TEXTUREUSAGE_COLOR_TARGET</b>, clear the texture to a color with this green intensity. Defaults to zero.</p>
<p>• <b>SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_B_FLOAT</b>: (Direct3D 12 only) if the texture usage is <b>SDL_GPU_TEXTUREUSAGE_COLOR_TARGET</b>, clear the texture to a color with this blue intensity. Defaults to zero.</p>
<p>• <b>SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_A_FLOAT</b>: (Direct3D 12 only) if the texture usage is <b>SDL_GPU_TEXTUREUSAGE_COLOR_TARGET</b>, clear the texture to a color with this alpha intensity. Defaults to zero.</p>
<p>• <b>SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_DEPTH_FLOAT</b>: (Direct3D 12 only) if the texture usage is <b>SDL_GPU_TEXTUREUSAGE_DEPTH_STENCIL_TARGET</b>, clear the texture to a depth of this value. Defaults to zero.</p>
<p>• <b>SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_STENCIL_NUMBER</b>: (Direct3D 12 only) if the texture usage is <b>SDL_GPU_TEXTUREUSAGE_DEPTH_STENCIL_TARGET</b>, clear the texture to a stencil of this Uint8 value. Defaults to zero.</p>
<p>• <b>SDL_PROP_GPU_TEXTURE_CREATE_NAME_STRING</b>: a name that can be displayed in debugging tools.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU Context.</dd> 
<dt><i>createinfo</i></dt> 
<dd>a struct describing the state of the texture to create.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a texture object on success, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UploadToGPUTexture</b>(3), <b>SDL_DownloadFromGPUTexture</b>(3), <b>SDL_BeginGPURenderPass</b>(3), <b>SDL_BeginGPUComputePass</b>(3), <b>SDL_BindGPUVertexSamplers</b>(3), <b>SDL_BindGPUVertexStorageTextures</b>(3), <b>SDL_BindGPUFragmentSamplers</b>(3), <b>SDL_BindGPUFragmentStorageTextures</b>(3), <b>SDL_BindGPUComputeStorageTextures</b>(3), <b>SDL_BlitGPUTexture</b>(3), <b>SDL_ReleaseGPUTexture</b>(3), <b>SDL_GPUTextureSupportsFormat</b>(3)</p>
