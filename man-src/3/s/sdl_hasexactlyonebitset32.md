---
title: "SDL_HasExactlyOneBitSet32(3)"
name: "sdl_hasexactlyonebitset32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hasexactlyonebitset32/"
description: "SDL_HasExactlyOneBitSet32 – Determine if a unsigned 32-bit value has exactly one bit set."
---

<p>SDL_HasExactlyOneBitSet32 – Determine if a unsigned 32-bit value has exactly one bit set.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_bits.h&gt;
SDL_FORCE_INLINE bool SDL_HasExactlyOneBitSet32(Uint32 x);</code></pre><h2>DESCRIPTION</h2>
<p>If there are no bits set <b></b>(<b>x</b> is zero), or more than one bit set, this returns false. If any one bit is exclusively set, this returns true.</p>
<p>Note that this is a forced-inline function in a header, and not a public API function available in the SDL library (which is to say, the code is embedded in the calling program and the linker and dynamic loader will not be able to find this function inside SDL itself).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the 32-bit value to examine.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if exactly one bit is set in <b>x</b>, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
