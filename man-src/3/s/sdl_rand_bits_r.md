---
title: "SDL_rand_bits_r(3)"
name: "sdl_rand_bits_r"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rand_bits_r/"
description: "SDL_rand_bits_r – Generate 32 pseudo-random bits."
---

<p>SDL_rand_bits_r – Generate 32 pseudo-random bits.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
Uint32 SDL_rand_bits_r(Uint64 *state);</code></pre><h2>DESCRIPTION</h2>
<p>You likely want to use <b>SDL_rand_r</b>() to get a psuedo-random number instead.</p>
<p>There are no guarantees as to the quality of the random sequence produced, and this should not be used for security (cryptography, passwords) or where money is on the line (loot-boxes, casinos). There are many random number libraries available with different characteristics and you should pick one of those to meet any serious needs.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>state</i></dt> 
<dd>a pointer to the current random number state, this may not be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a random value in the range of <b></b>[0-<b>SDL_MAX_UINT32</b>].</p>
 <h2>THREAD SAFETY</h2>
<p>This function is thread-safe, as long as the state pointer isn't shared between threads.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_rand_r</b>(3), <b>SDL_randf_r</b>(3)</p>
