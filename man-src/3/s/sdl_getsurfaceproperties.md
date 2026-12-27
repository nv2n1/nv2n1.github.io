---
title: "SDL_GetSurfaceProperties(3)"
name: "sdl_getsurfaceproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsurfaceproperties/"
description: "SDL_GetSurfaceProperties – Get the properties associated with a surface."
---

<p>SDL_GetSurfaceProperties – Get the properties associated with a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_PropertiesID SDL_GetSurfaceProperties(SDL_Surface *surface);</code></pre><h2>DESCRIPTION</h2>
<p>The following properties are understood by SDL:</p>
<p>• <b>SDL_PROP_SURFACE_SDR_WHITE_POINT_FLOAT</b>: for HDR10 and floating point surfaces, this defines the value of 100% diffuse white, with higher values being displayed in the High Dynamic Range headroom. This defaults to 203 for HDR10 surfaces and 1.0 for floating point surfaces.</p>
<p>• <b>SDL_PROP_SURFACE_HDR_HEADROOM_FLOAT</b>: for HDR10 and floating point surfaces, this defines the maximum dynamic range used by the content, in terms of the SDR white point. This defaults to 0.0, which disables tone mapping.</p>
<p>• <b>SDL_PROP_SURFACE_TONEMAP_OPERATOR_STRING</b>: the tone mapping operator used when compressing from a surface with high dynamic range to another with lower dynamic range. Currently this supports &quot;chrome&quot;, which uses the same tone mapping that Chrome uses for HDR content, the form &quot;*=N&quot;, where N is a floating point scale factor applied in linear space, and &quot;none&quot;, which disables tone mapping. This defaults to &quot;chrome&quot;.</p>
<p>• <b>SDL_PROP_SURFACE_HOTSPOT_X_NUMBER</b>: the hotspot pixel offset from the left edge of the image, if this surface is being used as a cursor.</p>
<p>• <b>SDL_PROP_SURFACE_HOTSPOT_Y_NUMBER</b>: the hotspot pixel offset from the top edge of the image, if this surface is being used as a cursor.</p>
<p>• <b>SDL_PROP_SURFACE_ROTATION_FLOAT</b>: the number of degrees a surface's data is meant to be rotated clockwise to make the image right-side up. Default 0. This is used by the camera API, if a mobile device is oriented differently than what its camera provides (i.e. - the camera always provides portrait images but the phone is being held in landscape orientation). Since SDL 3.4.0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
