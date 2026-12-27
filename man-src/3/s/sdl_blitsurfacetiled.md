---
title: "SDL_BlitSurfaceTiled(3)"
name: "sdl_blitsurfacetiled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_blitsurfacetiled/"
description: "SDL_BlitSurfaceTiled – Perform a tiled blit to a destination surface, which may be of a different format."
---

<p>SDL_BlitSurfaceTiled – Perform a tiled blit to a destination surface, which may be of a different format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_BlitSurfaceTiled(SDL_Surface *src, const SDL_Rect *srcrect, SDL_Surface *dst, const SDL_Rect *dstrect);</code></pre><h2>DESCRIPTION</h2>
<p>The pixels in <b>srcrect</b> will be repeated as many times as needed to completely fill <b>dstrect</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the <b>SDL_Surface</b> structure to be copied from.</dd> 
<dt><i>srcrect</i></dt> 
<dd>the <b>SDL_Rect</b> structure representing the rectangle to be copied, or NULL to copy the entire surface.</dd> 
<dt><i>dst</i></dt> 
<dd>the <b>SDL_Surface</b> structure that is the blit target.</dd> 
<dt><i>dstrect</i></dt> 
<dd>the <b>SDL_Rect</b> structure representing the target rectangle in the destination surface, or NULL to fill the entire surface.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Only one thread should be using the <b>src</b> and <b>dst</b> surfaces at any given time.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_blitsurface/">SDL_BlitSurface</a></b>(3)</p>
