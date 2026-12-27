---
title: "SDL_SIZE_MAX(3)"
name: "sdl_size_max"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_size_max/"
description: "SDL_SIZE_MAX – The largest value that a size_t can hold for the target platform."
---

<p>SDL_SIZE_MAX – The largest value that a <b>size_t</b> can hold for the target platform.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_SIZE_MAX SIZE_MAX</code></pre><h2>DESCRIPTION</h2>
<p><b>size_t</b> is generally the same size as a pointer in modern times, but this can get weird on very old and very esoteric machines. For example, on a 16-bit Intel 286, you might have a 32-bit &quot;far&quot; pointer (16-bit segment plus 16-bit offset), but <b>size_t</b> is 16 bits, because it can only deal with the offset into an individual segment.</p>
<p>In modern times, it's generally expected to cover an entire linear address space. But be careful!</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
