---
title: "SDL_GetRectAndLineIntersectionFloat(3)"
name: "sdl_getrectandlineintersectionfloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrectandlineintersectionfloat/"
description: "SDL_GetRectAndLineIntersectionFloat – Calculate the intersection of a rectangle and line segment with float precision."
---

<p>SDL_GetRectAndLineIntersectionFloat – Calculate the intersection of a rectangle and line segment with float precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_rect.h&gt;
bool SDL_GetRectAndLineIntersectionFloat(const SDL_FRect *rect, float *X1, float *Y1, float *X2, float *Y2);</code></pre><h2>DESCRIPTION</h2>
<p>This function is used to clip a line segment to a rectangle. A line segment contained entirely within the rectangle or that does not intersect will remain unchanged. A line segment that crosses the rectangle at either or both ends will be clipped to the boundary of the rectangle and the new coordinates saved in <b>X1</b>,</p>
<p><b>Y1</b>,</p>
<p><b>X2</b>, and/or <b>Y2</b> as necessary.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>rect</i></dt> 
<dd>an <b>SDL_FRect</b> structure representing the rectangle to intersect.</dd> 
<dt><i>X1</i></dt> 
<dd>a pointer to the starting X-coordinate of the line.</dd> 
<dt><i>Y1</i></dt> 
<dd>a pointer to the starting Y-coordinate of the line.</dd> 
<dt><i>X2</i></dt> 
<dd>a pointer to the ending X-coordinate of the line.</dd> 
<dt><i>Y2</i></dt> 
<dd>a pointer to the ending Y-coordinate of the line.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if there is an intersection, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
