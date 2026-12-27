---
title: "SDL_RectEmptyFloat(3)"
name: "sdl_rectemptyfloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rectemptyfloat/"
description: "SDL_RectEmptyFloat – Determine whether a floating point rectangle takes no space."
---

<p>SDL_RectEmptyFloat – Determine whether a floating point rectangle takes no space.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_rect.h&gt;
SDL_FORCE_INLINE bool SDL_RectEmptyFloat(const SDL_FRect *r);</code></pre><h2>DESCRIPTION</h2>
<p>A rectangle is considered &quot;empty&quot; for this function if <b>r</b> is NULL, or if <b>r</b>'s width and/or height are &lt; 0.0f.</p>
<p>Note that this is a forced-inline function in a header, and not a public API function available in the SDL library (which is to say, the code is embedded in the calling program and the linker and dynamic loader will not be able to find this function inside SDL itself).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>r</i></dt> 
<dd>the rectangle to test.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the rectangle is &quot;empty&quot;, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
