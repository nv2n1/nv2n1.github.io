---
title: "SDL_RotateSurface(3)"
name: "sdl_rotatesurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rotatesurface/"
description: "SDL_RotateSurface – Return a copy of a surface rotated clockwise a number of degrees."
---

<p>SDL_RotateSurface – Return a copy of a surface rotated clockwise a number of degrees.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Surface * SDL_RotateSurface(SDL_Surface *surface, float angle);</code></pre><h2>DESCRIPTION</h2>
<p>The angle of rotation can be negative for counter-clockwise rotation.</p>
<p>When the rotation isn't a multiple of 90 degrees, the resulting surface is larger than the original, with the background filled in with the colorkey, if available, or RGBA 255/255/255/0 if not.</p>
<p>If <b>surface</b> has the <b>SDL_PROP_SURFACE_ROTATION_FLOAT</b> property set on it, the new copy will have the adjusted value set: if the rotation property is 90 and <b>angle</b> was 30, the new surface will have a property value of 60 (that is: to be upright vs gravity, this surface needs to rotate 60 more degrees). However, note that further rotations on the new surface in this example will produce unexpected results, since the image will have resized and padded to accommodate the not-90 degree angle.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the surface to rotate.</dd> 
<dt><i>angle</i></dt> 
<dd>the rotation angle, in degrees.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a rotated copy of the surface or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
