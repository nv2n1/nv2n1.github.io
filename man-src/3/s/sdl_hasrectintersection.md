---
title: "SDL_HasRectIntersection(3)"
name: "sdl_hasrectintersection"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hasrectintersection/"
description: "SDL_HasRectIntersection – Determine whether two rectangles intersect."
---

<p>SDL_HasRectIntersection – Determine whether two rectangles intersect.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_rect.h&gt;
bool SDL_HasRectIntersection(const SDL_Rect *A, const SDL_Rect *B);</code></pre><h2>DESCRIPTION</h2>
<p>If either pointer is NULL the function will return false.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>A</i></dt> 
<dd>an <b>SDL_Rect</b> structure representing the first rectangle.</dd> 
<dt><i>B</i></dt> 
<dd>an <b>SDL_Rect</b> structure representing the second rectangle.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if there is an intersection, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRectIntersection</b>(3)</p>
