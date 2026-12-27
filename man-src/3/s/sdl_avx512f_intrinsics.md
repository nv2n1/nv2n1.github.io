---
title: "SDL_AVX512F_INTRINSICS(3)"
name: "sdl_avx512f_intrinsics"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_avx512f_intrinsics/"
description: "SDL_AVX512F_INTRINSICS – Defined if (and only if) the compiler supports Intel AVX-512F intrinsics."
---

<p>SDL_AVX512F_INTRINSICS – Defined if (and only if) the compiler supports Intel AVX-512F intrinsics.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_intrin.h&gt;
#define SDL_AVX512F_INTRINSICS 1</code></pre><h2>DESCRIPTION</h2>
<p>AVX-512F is also sometimes referred to as &quot;AVX-512 Foundation.&quot;</p>
<p>If this macro is defined, SDL will have already included <b>&lt;immintrin.h&gt;</b></p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AVX_INTRINSICS</b>(3), <b>SDL_AVX2_INTRINSICS</b>(3)</p>
