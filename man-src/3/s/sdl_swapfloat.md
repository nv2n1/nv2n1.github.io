---
title: "SDL_SwapFloat(3)"
name: "sdl_swapfloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_swapfloat/"
description: "SDL_SwapFloat – Byte-swap a floating point number."
---

<p>SDL_SwapFloat – Byte-swap a floating point number.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_endian.h&gt;
SDL_FORCE_INLINE float SDL_SwapFloat(float x);</code></pre><h2>DESCRIPTION</h2>
<p>This will always byte-swap the value, whether it's currently in the native byteorder of the system or not. You should use <b>SDL_SwapFloatLE</b> or <b>SDL_SwapFloatBE</b> instead, in most cases.</p>
<p>Note that this is a forced-inline function in a header, and not a public API function available in the SDL library (which is to say, the code is embedded in the calling program and the linker and dynamic loader will not be able to find this function inside SDL itself).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the value to byte-swap.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns x, with its bytes in the opposite endian order.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
