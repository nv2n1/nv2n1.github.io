---
title: "SDL_GPUSamplerCreateInfo(3)"
name: "sdl_gpusamplercreateinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpusamplercreateinfo/"
description: "SDL_GPUSamplerCreateInfo – A structure specifying the parameters of a sampler."
---

<p>SDL_GPUSamplerCreateInfo – A structure specifying the parameters of a sampler.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUSamplerCreateInfo
{
    SDL_GPUFilter min_filter;                  /**&lt; The minification filter to apply to lookups. */
    SDL_GPUFilter mag_filter;                  /**&lt; The magnification filter to apply to lookups. */
    SDL_GPUSamplerMipmapMode mipmap_mode;      /**&lt; The mipmap filter to apply to lookups. */
    SDL_GPUSamplerAddressMode address_mode_u;  /**&lt; The addressing mode for U coordinates outside [0, 1). */
    SDL_GPUSamplerAddressMode address_mode_v;  /**&lt; The addressing mode for V coordinates outside [0, 1). */
    SDL_GPUSamplerAddressMode address_mode_w;  /**&lt; The addressing mode for W coordinates outside [0, 1). */
    float mip_lod_bias;                        /**&lt; The bias to be added to mipmap LOD calculation. */
    float max_anisotropy;                      /**&lt; The anisotropy value clamp used by the sampler. If enable_anisotropy is false, this is ignored. */
    SDL_GPUCompareOp compare_op;               /**&lt; The comparison operator to apply to fetched data before filtering. */
    float min_lod;                             /**&lt; Clamps the minimum of the computed LOD value. */
    float max_lod;                             /**&lt; Clamps the maximum of the computed LOD value. */
    bool enable_anisotropy;                    /**&lt; true to enable anisotropic filtering. */
    bool enable_compare;                       /**&lt; true to enable comparison against a reference value during lookups. */
    Uint8 padding1;
    Uint8 padding2;
    SDL_PropertiesID props;                    /**&lt; A properties ID for extensions. Should be 0 if no extensions are needed. */
} SDL_GPUSamplerCreateInfo;</code></pre><h2>DESCRIPTION</h2>
<p>Note that mip_lod_bias is a no-op for the Metal driver. For Metal, LOD bias must be applied via shader instead.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUSampler</b>(3), <b>SDL_GPUFilter</b>(3type), <b>SDL_GPUSamplerMipmapMode</b>(3type), <b>SDL_GPUSamplerAddressMode</b>(3type), <b>SDL_GPUCompareOp</b>(3type)</p>
