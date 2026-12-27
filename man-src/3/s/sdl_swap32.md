---
title: "SDL_Swap32(3)"
name: "sdl_swap32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_swap32/"
description: "SDL_Swap32 – Byte-swap an unsigned 32-bit number."
---

<p>SDL_Swap32 – Byte-swap an unsigned 32-bit number.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_endian.h&gt;
SDL_FORCE_INLINE Uint32 SDL_Swap32(Uint32 x);</code></pre><h2>DESCRIPTION</h2>
<p>This will always byte-swap the value, whether it's currently in the native byteorder of the system or not. You should use <b>SDL_Swap32LE</b> or <b>SDL_Swap32BE</b> instead, in most cases.</p>
<p>Note that this is a forced-inline function in a header, and not a public API function available in the SDL library (which is to say, the code is embedded in the calling program and the linker and dynamic loader will not be able to find this function inside SDL itself).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the value to byte-swap.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>x</b>, with its bytes in the opposite endian order.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
