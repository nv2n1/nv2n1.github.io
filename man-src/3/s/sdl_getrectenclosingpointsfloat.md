---
title: "SDL_GetRectEnclosingPointsFloat(3)"
name: "sdl_getrectenclosingpointsfloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrectenclosingpointsfloat/"
description: "SDL_GetRectEnclosingPointsFloat – Calculate a minimal rectangle enclosing a set of points with float precision."
---

<p>SDL_GetRectEnclosingPointsFloat – Calculate a minimal rectangle enclosing a set of points with float precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_rect.h&gt;
bool SDL_GetRectEnclosingPointsFloat(const SDL_FPoint *points, int count, const SDL_FRect *clip, SDL_FRect *result);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>clip</b> is not NULL then only points inside of the clipping rectangle are considered.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>points</i></dt> 
<dd>an array of <b>SDL_FPoint</b> structures representing points to be enclosed.</dd> 
<dt><i>count</i></dt> 
<dd>the number of structures in the <b>points</b> array.</dd> 
<dt><i>clip</i></dt> 
<dd>an <b>SDL_FRect</b> used for clipping or NULL to enclose all points.</dd> 
<dt><i>result</i></dt> 
<dd>an <b>SDL_FRect</b> structure filled in with the minimal enclosing rectangle.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if any points were enclosed or false if all the points were outside of the clipping rectangle.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
