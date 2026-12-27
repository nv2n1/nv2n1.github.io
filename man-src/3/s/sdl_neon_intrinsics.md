---
title: "SDL_NEON_INTRINSICS(3)"
name: "sdl_neon_intrinsics"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_neon_intrinsics/"
description: "SDL_NEON_INTRINSICS – Defined if (and only if) the compiler supports ARM NEON intrinsics."
---

<p>SDL_NEON_INTRINSICS – Defined if (and only if) the compiler supports ARM NEON intrinsics.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_intrin.h&gt;
#define SDL_NEON_INTRINSICS 1</code></pre><h2>DESCRIPTION</h2>
<p>If this macro is defined, SDL will have already included <b>&lt;armintr.h&gt;</b></p>
<p><b>&lt;arm_neon.h&gt;</b>,</p>
<p><b>&lt;arm64intr.h&gt;</b>, and <b>&lt;arm64_neon.h&gt;</b>, as appropriate.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
