---
title: "SDL_CreateTextureWithProperties(3)"
name: "sdl_createtexturewithproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createtexturewithproperties/"
description: "SDL_CreateTextureWithProperties – Create a texture for a rendering context with the specified properties."
---

<p>SDL_CreateTextureWithProperties – Create a texture for a rendering context with the specified properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Texture * SDL_CreateTextureWithProperties(SDL_Renderer *renderer, SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>These are the supported properties:</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_COLORSPACE_NUMBER</b>: an <b>SDL_Colorspace</b> value describing the texture colorspace, defaults to <b>SDL_COLORSPACE_SRGB_LINEAR</b> for floating point textures, <b>SDL_COLORSPACE_HDR10</b> for 10-bit textures, <b>SDL_COLORSPACE_SRGB</b> for other RGB textures and <b>SDL_COLORSPACE_JPEG</b> for YUV textures.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_FORMAT_NUMBER</b>: one of the enumerated values in <b>SDL_PixelFormat</b>, defaults to the best RGBA format for the renderer</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_ACCESS_NUMBER</b>: one of the enumerated values in <b>SDL_TextureAccess</b>, defaults to <b>SDL_TEXTUREACCESS_STATIC</b></p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_WIDTH_NUMBER</b>: the width of the texture in pixels, required</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_HEIGHT_NUMBER</b>: the height of the texture in pixels, required</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_PALETTE_POINTER</b>: an <b>SDL_Palette</b> to use with palettized texture formats. This can be set later with <b>SDL_SetTexturePalette</b>()</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_SDR_WHITE_POINT_FLOAT</b>: for HDR10 and floating point textures, this defines the value of 100% diffuse white, with higher values being displayed in the High Dynamic Range headroom. This defaults to 100 for HDR10 textures and 1.0 for floating point textures.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_HDR_HEADROOM_FLOAT</b>: for HDR10 and floating point textures, this defines the maximum dynamic range used by the content, in terms of the SDR white point. This would be equivalent to maxCLL / <b>SDL_PROP_TEXTURE_CREATE_SDR_WHITE_POINT_FLOAT</b> for HDR10 content. If this is defined, any values outside the range supported by the display will be scaled into the available HDR headroom, otherwise they are clipped.</p>
<p>With the direct3d11 renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_D3D11_TEXTURE_POINTER</b>: the ID3D11Texture2D associated with the texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_D3D11_TEXTURE_U_POINTER</b>: the ID3D11Texture2D associated with the U plane of a YUV texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_D3D11_TEXTURE_V_POINTER</b>: the ID3D11Texture2D associated with the V plane of a YUV texture, if you want to wrap an existing texture.</p>
<p>With the direct3d12 renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_D3D12_TEXTURE_POINTER</b>: the ID3D12Resource associated with the texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_D3D12_TEXTURE_U_POINTER</b>: the ID3D12Resource associated with the U plane of a YUV texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_D3D12_TEXTURE_V_POINTER</b>: the ID3D12Resource associated with the V plane of a YUV texture, if you want to wrap an existing texture.</p>
<p>With the metal renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_METAL_PIXELBUFFER_POINTER</b>: the CVPixelBufferRef associated with the texture, if you want to create a texture from an existing pixel buffer.</p>
<p>With the opengl renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_OPENGL_TEXTURE_NUMBER</b>: the GLuint texture associated with the texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_OPENGL_TEXTURE_UV_NUMBER</b>: the GLuint texture associated with the UV plane of an NV12 texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_OPENGL_TEXTURE_U_NUMBER</b>: the GLuint texture associated with the U plane of a YUV texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_OPENGL_TEXTURE_V_NUMBER</b>: the GLuint texture associated with the V plane of a YUV texture, if you want to wrap an existing texture.</p>
<p>With the opengles2 renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_OPENGLES2_TEXTURE_NUMBER</b>: the GLuint texture associated with the texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_OPENGLES2_TEXTURE_UV_NUMBER</b>: the GLuint texture associated with the UV plane of an NV12 texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_OPENGLES2_TEXTURE_U_NUMBER</b>: the GLuint texture associated with the U plane of a YUV texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_OPENGLES2_TEXTURE_V_NUMBER</b>: the GLuint texture associated with the V plane of a YUV texture, if you want to wrap an existing texture.</p>
<p>With the vulkan renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_VULKAN_TEXTURE_NUMBER</b>: the VkImage associated with the texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_VULKAN_LAYOUT_NUMBER</b>: the VkImageLayout for the VkImage, defaults to VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL.</p>
<p>With the GPU renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_GPU_TEXTURE_POINTER</b>: the <b>SDL_GPUTexture</b> associated with the texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_GPU_TEXTURE_UV_NUMBER</b>: the <b>SDL_GPUTexture</b> associated with the UV plane of an NV12 texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_GPU_TEXTURE_U_NUMBER</b>: the <b>SDL_GPUTexture</b> associated with the U plane of a YUV texture, if you want to wrap an existing texture.</p>
<p>• <b>SDL_PROP_TEXTURE_CREATE_GPU_TEXTURE_V_NUMBER</b>: the <b>SDL_GPUTexture</b> associated with the V plane of a YUV texture, if you want to wrap an existing texture.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>props</i></dt> 
<dd>the properties to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the created texture or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProperties</b>(3), <b>SDL_CreateTexture</b>(3), <b>SDL_CreateTextureFromSurface</b>(3), <b>SDL_DestroyTexture</b>(3), <b>SDL_GetTextureSize</b>(3), <b>SDL_UpdateTexture</b>(3)</p>
