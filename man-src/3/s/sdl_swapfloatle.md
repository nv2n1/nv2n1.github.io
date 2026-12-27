---
title: "SDL_SwapFloatLE(3)"
name: "sdl_swapfloatle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_swapfloatle/"
description: "SDL_SwapFloatLE – Swap a floating point value from littleendian to native byte order."
---

<p>SDL_SwapFloatLE – Swap a floating point value from littleendian to native byte order.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_endian.h&gt;
#define SDL_SwapFloatLE(x) SwapOnlyIfNecessary(x)</code></pre><h2>DESCRIPTION</h2>
<p>If this is running on a littleendian system, <b>x</b> is returned unchanged.</p>
<p>This macro never references <b>x</b> more than once, avoiding side effects.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the value to swap, in littleendian byte order.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>x</b> in native byte order.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
