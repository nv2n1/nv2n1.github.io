---
title: "SDL_RenderTexture9GridTiled(3)"
name: "sdl_rendertexture9gridtiled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rendertexture9gridtiled/"
description: "SDL_RenderTexture9GridTiled – Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision."
---

<p>SDL_RenderTexture9GridTiled – Perform a scaled copy using the 9-grid algorithm to the current rendering target at subpixel precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderTexture9GridTiled(SDL_Renderer *renderer, SDL_Texture *texture, const SDL_FRect *srcrect, float left_width, float right_width, float top_height, float bottom_height, float scale, const SDL_FRect *dstrect, float tileScale);</code></pre><h2>DESCRIPTION</h2>
<p>The pixels in the texture are split into a 3x3 grid, using the different corner sizes for each corner, and the sides and center making up the remaining pixels. The corners are then scaled using <b>scale</b> and fit into the corners of the destination rectangle. The sides and center are then tiled into place to cover the remaining destination rectangle.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer which should copy parts of a texture.</dd> 
<dt><i>texture</i></dt> 
<dd>the source texture.</dd> 
<dt><i>srcrect</i></dt> 
<dd>the <b>SDL_Rect</b> structure representing the rectangle to be used for the 9-grid, or NULL to use the entire texture.</dd> 
<dt><i>left_width</i></dt> 
<dd>the width, in pixels, of the left corners in <b>srcrect</b>.  </dd> 
<dt><i>right_width</i></dt> 
<dd>the width, in pixels, of the right corners in <b>srcrect</b>.  </dd> 
<dt><i>top_height</i></dt> 
<dd>the height, in pixels, of the top corners in <b>srcrect</b>.  </dd> 
<dt><i>bottom_height</i></dt> 
<dd>the height, in pixels, of the bottom corners in <b>srcrect</b>.  </dd> 
<dt><i>scale</i></dt> 
<dd>the scale used to transform the corner of <b>srcrect</b> into the corner of <b>dstrect</b>, or 0.0f for an unscaled copy.</dd> 
<dt><i>dstrect</i></dt> 
<dd>a pointer to the destination rectangle, or NULL for the entire rendering target.</dd> 
<dt><i>tileScale</i></dt> 
<dd>the scale used to transform the borders and center of <b>srcrect</b> into the borders and middle of <b>dstrect</b>, or 1.0f for an unscaled copy.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderTexture</b>(3), <b>SDL_RenderTexture9Grid</b>(3)</p>
