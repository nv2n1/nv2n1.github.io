---
title: "SDLCALL(3)"
name: "sdlcall"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlcall/"
description: "SDLCALL – A macro to set a function's calling conventions."
---

<p>SDLCALL – A macro to set a function's calling conventions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDLCALL __cdecl</code></pre><h2>DESCRIPTION</h2>
<p>SDL uses this macro for all its public functions, and any callbacks it defines. This macro guarantees that calling conventions match between SDL and the app, even if the two were built with different compilers or optimization settings.</p>
<p>When writing a callback function, it is very important for it to be correctly tagged with SDLCALL, as mismatched calling conventions can cause strange behaviors and can be difficult to diagnose. Plus, on many platforms, SDLCALL is defined to nothing, so compilers won't be able to warn that the tag is missing.</p>
<p>This symbol is used in SDL's headers, but apps and other libraries are welcome to use it for their own interfaces as well.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
