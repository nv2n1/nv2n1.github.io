---
title: "SDL_BlitSurface9Grid(3)"
name: "sdl_blitsurface9grid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_blitsurface9grid/"
description: "SDL_BlitSurface9Grid – Perform a scaled blit using the 9-grid algorithm to a destination surface, which may be of a different format."
---

<p>SDL_BlitSurface9Grid – Perform a scaled blit using the 9-grid algorithm to a destination surface, which may be of a different format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_BlitSurface9Grid(SDL_Surface *src, const SDL_Rect *srcrect, int left_width, int right_width, int top_height, int bottom_height, float scale, SDL_ScaleMode scaleMode, SDL_Surface *dst, const SDL_Rect *dstrect);</code></pre><h2>DESCRIPTION</h2>
<p>The pixels in the source surface are split into a 3x3 grid, using the different corner sizes for each corner, and the sides and center making up the remaining pixels. The corners are then scaled using <b>scale</b> and fit into the corners of the destination rectangle. The sides and center are then stretched into place to cover the remaining destination rectangle.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the <b>SDL_Surface</b> structure to be copied from.</dd> 
<dt><i>srcrect</i></dt> 
<dd>the <b>SDL_Rect</b> structure representing the rectangle to be used for the 9-grid, or NULL to use the entire surface.</dd> 
<dt><i>left_width</i></dt> 
<dd>the width, in pixels, of the left corners in <b>srcrect</b>.  </dd> 
<dt><i>right_width</i></dt> 
<dd>the width, in pixels, of the right corners in <b>srcrect</b>.  </dd> 
<dt><i>top_height</i></dt> 
<dd>the height, in pixels, of the top corners in <b>srcrect</b>.  </dd> 
<dt><i>bottom_height</i></dt> 
<dd>the height, in pixels, of the bottom corners in <b>srcrect</b>.  </dd> 
<dt><i>scale</i></dt> 
<dd>the scale used to transform the corner of <b>srcrect</b> into the corner of <b>dstrect</b>, or 0.0f for an unscaled blit.</dd> 
<dt><i>scaleMode</i></dt> 
<dd>scale algorithm to be used.</dd> 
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
