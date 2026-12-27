---
title: "SDL_HAS_TARGET_ATTRIBS(3)"
name: "sdl_has_target_attribs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_has_target_attribs/"
description: "SDL_HAS_TARGET_ATTRIBS – A macro to decide if the compiler supports __attribute__((target))."
---

<p>SDL_HAS_TARGET_ATTRIBS – A macro to decide if the compiler supports <b>__attribute__((target))</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_intrin.h&gt;
#define SDL_HAS_TARGET_ATTRIBS</code></pre><h2>DESCRIPTION</h2>
<p>Even though this is defined in SDL's public headers, it is generally not used directly by apps. Apps should probably just use <b>SDL_TARGETING</b> directly, instead.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_TARGETING</b>(3)</p>
