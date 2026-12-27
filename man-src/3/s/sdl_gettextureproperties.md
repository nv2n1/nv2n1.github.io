---
title: "SDL_GetTextureProperties(3)"
name: "sdl_gettextureproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettextureproperties/"
description: "SDL_GetTextureProperties – Get the properties associated with a texture."
---

<p>SDL_GetTextureProperties – Get the properties associated with a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_PropertiesID SDL_GetTextureProperties(SDL_Texture *texture);</code></pre><h2>DESCRIPTION</h2>
<p>The following read-only properties are provided by SDL:</p>
<p>• <b>SDL_PROP_TEXTURE_COLORSPACE_NUMBER</b>: an <b>SDL_Colorspace</b> value describing the texture colorspace.</p>
<p>• <b>SDL_PROP_TEXTURE_FORMAT_NUMBER</b>: one of the enumerated values in <b>SDL_PixelFormat</b>.</p>
<p>• <b>SDL_PROP_TEXTURE_ACCESS_NUMBER</b>: one of the enumerated values in <b>SDL_TextureAccess</b>.</p>
<p>• <b>SDL_PROP_TEXTURE_WIDTH_NUMBER</b>: the width of the texture in pixels.</p>
<p>• <b>SDL_PROP_TEXTURE_HEIGHT_NUMBER</b>: the height of the texture in pixels.</p>
<p>• <b>SDL_PROP_TEXTURE_SDR_WHITE_POINT_FLOAT</b>: for HDR10 and floating point textures, this defines the value of 100% diffuse white, with higher values being displayed in the High Dynamic Range headroom. This defaults to 100 for HDR10 textures and 1.0 for other textures.</p>
<p>• <b>SDL_PROP_TEXTURE_HDR_HEADROOM_FLOAT</b>: for HDR10 and floating point textures, this defines the maximum dynamic range used by the content, in terms of the SDR white point. If this is defined, any values outside the range supported by the display will be scaled into the available HDR headroom, otherwise they are clipped. This defaults to 1.0 for SDR textures, 4.0 for HDR10 textures, and no default for floating point textures.</p>
<p>With the direct3d11 renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_D3D11_TEXTURE_POINTER</b>: the ID3D11Texture2D associated with the texture</p>
<p>• <b>SDL_PROP_TEXTURE_D3D11_TEXTURE_U_POINTER</b>: the ID3D11Texture2D associated with the U plane of a YUV texture</p>
<p>• <b>SDL_PROP_TEXTURE_D3D11_TEXTURE_V_POINTER</b>: the ID3D11Texture2D associated with the V plane of a YUV texture</p>
<p>With the direct3d12 renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_D3D12_TEXTURE_POINTER</b>: the ID3D12Resource associated with the texture</p>
<p>• <b>SDL_PROP_TEXTURE_D3D12_TEXTURE_U_POINTER</b>: the ID3D12Resource associated with the U plane of a YUV texture</p>
<p>• <b>SDL_PROP_TEXTURE_D3D12_TEXTURE_V_POINTER</b>: the ID3D12Resource associated with the V plane of a YUV texture</p>
<p>With the vulkan renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_VULKAN_TEXTURE_NUMBER</b>: the VkImage associated with the texture</p>
<p>With the opengl renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_OPENGL_TEXTURE_NUMBER</b>: the GLuint texture associated with the texture</p>
<p>• <b>SDL_PROP_TEXTURE_OPENGL_TEXTURE_UV_NUMBER</b>: the GLuint texture associated with the UV plane of an NV12 texture</p>
<p>• <b>SDL_PROP_TEXTURE_OPENGL_TEXTURE_U_NUMBER</b>: the GLuint texture associated with the U plane of a YUV texture</p>
<p>• <b>SDL_PROP_TEXTURE_OPENGL_TEXTURE_V_NUMBER</b>: the GLuint texture associated with the V plane of a YUV texture</p>
<p>• <b>SDL_PROP_TEXTURE_OPENGL_TEXTURE_TARGET_NUMBER</b>: the GLenum for the texture target <b></b>(<b>GL_TEXTURE_2D</b>,</p>
<p><b>GL_TEXTURE_RECTANGLE_ARB</b>, etc)</p>
<p>• <b>SDL_PROP_TEXTURE_OPENGL_TEX_W_FLOAT</b>: the texture coordinate width of the texture (0.0 - 1.0)</p>
<p>• <b>SDL_PROP_TEXTURE_OPENGL_TEX_H_FLOAT</b>: the texture coordinate height of the texture (0.0 - 1.0)</p>
<p>With the opengles2 renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_NUMBER</b>: the GLuint texture associated with the texture</p>
<p>• <b>SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_UV_NUMBER</b>: the GLuint texture associated with the UV plane of an NV12 texture</p>
<p>• <b>SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_U_NUMBER</b>: the GLuint texture associated with the U plane of a YUV texture</p>
<p>• <b>SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_V_NUMBER</b>: the GLuint texture associated with the V plane of a YUV texture</p>
<p>• <b>SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_TARGET_NUMBER</b>: the GLenum for the texture target <b></b>(<b>GL_TEXTURE_2D</b>,</p>
<p><b>GL_TEXTURE_EXTERNAL_OES</b>, etc)</p>
<p>With the gpu renderer:</p>
<p>• <b>SDL_PROP_TEXTURE_GPU_TEXTURE_POINTER</b>: the <b>SDL_GPUTexture</b> associated with the texture</p>
<p>• <b>SDL_PROP_TEXTURE_GPU_TEXTURE_UV_POINTER</b>: the <b>SDL_GPUTexture</b> associated with the UV plane of an NV12 texture</p>
<p>• <b>SDL_PROP_TEXTURE_GPU_TEXTURE_U_POINTER</b>: the <b>SDL_GPUTexture</b> associated with the U plane of a YUV texture</p>
<p>• <b>SDL_PROP_TEXTURE_GPU_TEXTURE_V_POINTER</b>: the <b>SDL_GPUTexture</b> associated with the V plane of a YUV texture</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
