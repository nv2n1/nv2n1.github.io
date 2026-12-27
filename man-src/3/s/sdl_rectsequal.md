---
title: "SDL_RectsEqual(3)"
name: "sdl_rectsequal"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rectsequal/"
description: "SDL_RectsEqual – Determine whether two rectangles are equal."
---

<p>SDL_RectsEqual – Determine whether two rectangles are equal.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_rect.h&gt;
SDL_FORCE_INLINE bool SDL_RectsEqual(const SDL_Rect *a, const SDL_Rect *b);</code></pre><h2>DESCRIPTION</h2>
<p>Rectangles are considered equal if both are not NULL and each of their x, y, width and height match.</p>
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
