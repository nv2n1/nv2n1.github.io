---
title: "SDL_StretchSurface(3)"
name: "sdl_stretchsurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_stretchsurface/"
description: "SDL_StretchSurface – Perform a stretched pixel copy from one surface to another."
---

<p>SDL_StretchSurface – Perform a stretched pixel copy from one surface to another.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_StretchSurface(SDL_Surface *src, const SDL_Rect *srcrect, SDL_Surface *dst, const SDL_Rect *dstrect, SDL_ScaleMode scaleMode);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the <b>SDL_Surface</b> structure to be copied from.</dd> 
<dt><i>srcrect</i></dt> 
<dd>the <b>SDL_Rect</b> structure representing the rectangle to be copied, or NULL to copy the entire surface.</dd> 
<dt><i>dst</i></dt> 
<dd>the <b>SDL_Surface</b> structure that is the blit target.</dd> 
<dt><i>dstrect</i></dt> 
<dd>the <b>SDL_Rect</b> structure representing the target rectangle in the destination surface, or NULL to fill the entire destination surface.</dd> 
<dt><i>scaleMode</i></dt> 
<dd>the <b>SDL_ScaleMode</b> to be used.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Only one thread should be using the <b>src</b> and <b>dst</b> surfaces at any given time.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BlitSurfaceScaled</b>(3)</p>
