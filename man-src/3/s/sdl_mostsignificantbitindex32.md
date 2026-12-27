---
title: "SDL_MostSignificantBitIndex32(3)"
name: "sdl_mostsignificantbitindex32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mostsignificantbitindex32/"
description: "SDL_MostSignificantBitIndex32 – Get the index of the most significant (set) bit in a 32-bit number."
---

<p>SDL_MostSignificantBitIndex32 – Get the index of the most significant (set) bit in a 32-bit number.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_bits.h&gt;
SDL_FORCE_INLINE int SDL_MostSignificantBitIndex32(Uint32 x);</code></pre><h2>DESCRIPTION</h2>
<p>This operation can also be stated as &quot;count leading zeroes&quot; and &quot;log base 2&quot;.</p>
<p>Note that this is a forced-inline function in a header, and not a public API function available in the SDL library (which is to say, the code is embedded in the calling program and the linker and dynamic loader will not be able to find this function inside SDL itself).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the 32-bit value to examine.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the index of the most significant bit, or -1 if the value is 0.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
