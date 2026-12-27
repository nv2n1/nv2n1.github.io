---
title: "SDL_RectsEqualFloat(3)"
name: "sdl_rectsequalfloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rectsequalfloat/"
description: "SDL_RectsEqualFloat – Determine whether two floating point rectangles are equal, within a default epsilon."
---

<p>SDL_RectsEqualFloat – Determine whether two floating point rectangles are equal, within a default epsilon.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_rect.h&gt;
SDL_FORCE_INLINE bool SDL_RectsEqualFloat(const SDL_FRect *a, const SDL_FRect *b);</code></pre><h2>DESCRIPTION</h2>
<p>Rectangles are considered equal if both are not NULL and each of their x, y, width and height are within <b>SDL_FLT_EPSILON</b> of each other. This is often a reasonable way to compare two floating point rectangles and deal with the slight precision variations in floating point calculations that tend to pop up.</p>
<p>Note that this is a forced-inline function in a header, and not a public API function available in the SDL library (which is to say, the code is embedded in the calling program and the linker and dynamic loader will not be able to find this function inside SDL itself).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>a</i></dt> 
<dd>the first rectangle to test.</dd> 
<dt><i>b</i></dt> 
<dd>the second rectangle to test.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the rectangles are equal, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RectsEqualEpsilon</b>(3)</p>
