---
title: "SDL_FLT_EPSILON(3)"
name: "sdl_flt_epsilon"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_flt_epsilon/"
description: "SDL_FLT_EPSILON – Epsilon constant, used for comparing floating-point numbers."
---

<p>SDL_FLT_EPSILON – Epsilon constant, used for comparing floating-point numbers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_FLT_EPSILON 1.1920928955078125e-07F /* 0x0.000002p0 */</code></pre><h2>DESCRIPTION</h2>
<p>Equals by default to platform-defined <b>FLT_EPSILON</b>, or <b>1.1920928955078125e-07F</b> if that's not available.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
