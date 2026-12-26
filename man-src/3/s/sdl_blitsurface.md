---
title: "sdl_blitsurface(3)"
name: "sdl_blitsurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_blitsurface/"
description: "SDL_BlitSurface – Performs a fast blit from the source surface to the destination surface with clipping."
---

<p>SDL_BlitSurface – Performs a fast blit from the source surface to the destination surface with clipping.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_BlitSurface(SDL_Surface *src, const SDL_Rect *srcrect, SDL_Surface *dst, const SDL_Rect *dstrect);</code></pre><h2>DESCRIPTION</h2>
<p>If either <b>srcrect</b> or <b>dstrect</b> are NULL, the entire surface <b></b>(<b>src</b> or <b>dst</b>) is copied while ensuring clipping to <b>dst-&gt;clip_rect</b>.</p>
<p>The blit function should not be called on a locked surface.</p>
<p>The blit semantics for surfaces with and without blending and colorkey are defined as follows:</p>

<dl> 
 
<dd> <pre>   RGBA-&gt;RGB:
     Source surface blend mode set to SDL_BLENDMODE_BLEND:
      alpha-blend (using the source alpha-channel and per-surface alpha)
      SDL_SRCCOLORKEY ignored.
    Source surface blend mode set to SDL_BLENDMODE_NONE:
      copy RGB.
      if SDL_SRCCOLORKEY set, only copy the pixels that do not match the
      RGB values of the source color key, ignoring alpha in the
      comparison.
  RGB-&gt;RGBA:
    Source surface blend mode set to SDL_BLENDMODE_BLEND:
      alpha-blend (using the source per-surface alpha)
    Source surface blend mode set to SDL_BLENDMODE_NONE:
      copy RGB, set destination alpha to source per-surface alpha value.
    both:
      if SDL_SRCCOLORKEY set, only copy the pixels that do not match the
      source color key.
  RGBA-&gt;RGBA:
    Source surface blend mode set to SDL_BLENDMODE_BLEND:
      alpha-blend (using the source alpha-channel and per-surface alpha)
      SDL_SRCCOLORKEY ignored.
    Source surface blend mode set to SDL_BLENDMODE_NONE:
      copy all of RGBA to the destination.
      if SDL_SRCCOLORKEY set, only copy the pixels that do not match the
      RGB values of the source color key, ignoring alpha in the
      comparison.
  RGB-&gt;RGB:
    Source surface blend mode set to SDL_BLENDMODE_BLEND:
      alpha-blend (using the source per-surface alpha)
    Source surface blend mode set to SDL_BLENDMODE_NONE:
      copy RGB.
    both:
      if SDL_SRCCOLORKEY set, only copy the pixels that do not match the
      source color key.
    </pre> </dd>
</dl> <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the <b>SDL_Surface</b> structure to be copied from.</dd> 
<dt><i>srcrect</i></dt> 
<dd>the <b>SDL_Rect</b> structure representing the rectangle to be copied, or NULL to copy the entire surface.</dd> 
<dt><i>dst</i></dt> 
<dd>the <b>SDL_Surface</b> structure that is the blit target.</dd> 
<dt><i>dstrect</i></dt> 
<dd>the <b>SDL_Rect</b> structure representing the x and y position in the destination surface, or NULL for (0,0). The width and height are ignored, and are copied from <b>srcrect</b>. If you want a specific width and height, you should use <b>SDL_BlitSurfaceScaled</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Only one thread should be using the <b>src</b> and <b>dst</b> surfaces at any given time.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BlitSurfaceScaled</b>(3)</p>
