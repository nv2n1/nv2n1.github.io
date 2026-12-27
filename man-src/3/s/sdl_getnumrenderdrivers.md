---
title: "SDL_GetNumRenderDrivers(3)"
name: "sdl_getnumrenderdrivers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getnumrenderdrivers/"
description: "SDL_GetNumRenderDrivers – Get the number of 2D rendering drivers available for the current display."
---

<p>SDL_GetNumRenderDrivers – Get the number of 2D rendering drivers available for the current display.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
int SDL_GetNumRenderDrivers(void);</code></pre><h2>DESCRIPTION</h2>
<p>A render driver is a set of code that handles rendering and texture management on a particular display. Normally there is only one, but some drivers may have several available with different capabilities.</p>
<p>There may be none if SDL was compiled without render support.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the number of built in render drivers.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateRenderer</b>(3), <b>SDL_GetRenderDriver</b>(3)</p>
