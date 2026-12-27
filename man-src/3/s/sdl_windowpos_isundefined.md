---
title: "SDL_WINDOWPOS_ISUNDEFINED(3)"
name: "sdl_windowpos_isundefined"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_windowpos_isundefined/"
description: "SDL_WINDOWPOS_ISUNDEFINED – A macro to test if the window position is marked as \"undefined.\""
---

<p>SDL_WINDOWPOS_ISUNDEFINED – A macro to test if the window position is marked as &quot;undefined.&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
#define SDL_WINDOWPOS_ISUNDEFINED(X)    (((X)&amp;0xFFFF0000) == SDL_WINDOWPOS_UNDEFINED_MASK)</code></pre><h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>X</i></dt> 
<dd>the window position value.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowPosition</b>(3)</p>
