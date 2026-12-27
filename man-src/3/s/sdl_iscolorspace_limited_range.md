---
title: "SDL_ISCOLORSPACE_LIMITED_RANGE(3)"
name: "sdl_iscolorspace_limited_range"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iscolorspace_limited_range/"
description: "SDL_ISCOLORSPACE_LIMITED_RANGE – A macro to determine if an SDL_Colorspace has a limited range."
---

<p>SDL_ISCOLORSPACE_LIMITED_RANGE – A macro to determine if an <b>SDL_Colorspace</b> has a limited range.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_ISCOLORSPACE_LIMITED_RANGE(cspace)       (SDL_COLORSPACERANGE(cspace) != SDL_COLOR_RANGE_FULL)</code></pre><h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>cspace</i></dt> 
<dd>an <b>SDL_Colorspace</b> to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if limited range, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
