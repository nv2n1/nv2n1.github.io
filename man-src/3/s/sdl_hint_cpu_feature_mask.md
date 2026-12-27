---
title: "SDL_HINT_CPU_FEATURE_MASK(3)"
name: "sdl_hint_cpu_feature_mask"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_cpu_feature_mask/"
description: "SDL_HINT_CPU_FEATURE_MASK – A variable that limits what CPU features are available."
---

<p>SDL_HINT_CPU_FEATURE_MASK – A variable that limits what CPU features are available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_CPU_FEATURE_MASK "SDL_CPU_FEATURE_MASK"</code></pre><h2>DESCRIPTION</h2>
<p>By default, SDL marks all features the current CPU supports as available. This hint allows the enabled features to be limited to a subset.</p>
<p>When the hint is unset, or empty, SDL will enable all detected CPU features.</p>
<p>The variable can be set to a comma separated list containing the following items:</p>
<p>• &quot;all&quot;</p>
<p>• &quot;altivec&quot;</p>
<p>• &quot;sse&quot;</p>
<p>• &quot;sse2&quot;</p>
<p>• &quot;sse3&quot;</p>
<p>• &quot;sse41&quot;</p>
<p>• &quot;sse42&quot;</p>
<p>• &quot;avx&quot;</p>
<p>• &quot;avx2&quot;</p>
<p>• &quot;avx512f&quot;</p>
<p>• &quot;arm-simd&quot;</p>
<p>• &quot;neon&quot;</p>
<p>• &quot;lsx&quot;</p>
<p>• &quot;lasx&quot;</p>
<p>The items can be prefixed by '+'/'-' to add/remove features.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
