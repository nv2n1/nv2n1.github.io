---
title: "SDL_PointInRect(3)"
name: "sdl_pointinrect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pointinrect/"
description: "SDL_PointInRect – Determine whether a point resides inside a rectangle."
---

<p>SDL_PointInRect – Determine whether a point resides inside a rectangle.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_rect.h&gt;
SDL_FORCE_INLINE bool SDL_PointInRect(const SDL_Point *p, const SDL_Rect *r);</code></pre><h2>DESCRIPTION</h2>
<p>A point is considered part of a rectangle if both <b>p</b> and <b>r</b> are not NULL, and <b>p</b>'s x and y coordinates are &gt;= to the rectangle's top left corner, and &lt; the rectangle's x+w and y+h. So a 1x1 rectangle considers point (0,0) as &quot;inside&quot; and (0,1) as not.</p>
<p>Note that this is a forced-inline function in a header, and not a public API function available in the SDL library (which is to say, the code is embedded in the calling program and the linker and dynamic loader will not be able to find this function inside SDL itself).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>p</i></dt> 
<dd>the point to test.</dd> 
<dt><i>r</i></dt> 
<dd>the rectangle to test.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if <b>p</b> is contained by <b>r</b>, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
