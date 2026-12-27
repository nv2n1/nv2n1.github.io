---
title: "SDL_BlitSurfaceUncheckedScaled(3)"
name: "sdl_blitsurfaceuncheckedscaled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_blitsurfaceuncheckedscaled/"
description: "SDL_BlitSurfaceUncheckedScaled – Perform low-level surface scaled blitting only."
---

<p>SDL_BlitSurfaceUncheckedScaled – Perform low-level surface scaled blitting only.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_BlitSurfaceUncheckedScaled(SDL_Surface *src, const SDL_Rect *srcrect, SDL_Surface *dst, const SDL_Rect *dstrect, SDL_ScaleMode scaleMode);</code></pre><h2>DESCRIPTION</h2>
<p>This is a semi-private function and it performs low-level surface blitting, assuming the input rectangles have already been clipped.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the <b>SDL_Surface</b> structure to be copied from.</dd> 
<dt><i>srcrect</i></dt> 
<dd>the <b>SDL_Rect</b> structure representing the rectangle to be copied, may not be NULL.</dd> 
<dt><i>dst</i></dt> 
<dd>the <b>SDL_Surface</b> structure that is the blit target.</dd> 
<dt><i>dstrect</i></dt> 
<dd>the <b>SDL_Rect</b> structure representing the target rectangle in the destination surface, may not be NULL.</dd> 
<dt><i>scaleMode</i></dt> 
<dd>the <b>SDL_ScaleMode</b> to be used.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Only one thread should be using the <b>src</b> and <b>dst</b> surfaces at any given time.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BlitSurfaceScaled</b>(3)</p>
