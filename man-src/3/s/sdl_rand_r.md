---
title: "SDL_rand_r(3)"
name: "sdl_rand_r"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rand_r/"
description: "SDL_rand_r – Generate a pseudo-random number less than n for positive n"
---

<p>SDL_rand_r – Generate a pseudo-random number less than n for positive n</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
Sint32 SDL_rand_r(Uint64 *state, Sint32 n);</code></pre><h2>DESCRIPTION</h2>
<p>The method used is faster and of better quality than <b>rand() % n</b>. Odds are roughly 99.9% even for n = 1 million. Evenness is better for smaller n, and much worse as n gets bigger.</p>
<p>Example: to simulate a d6 use <b>SDL_rand_r(state, 6) + 1</b> The +1 converts 0..5 to 1..6</p>
<p>If you want to generate a pseudo-random number in the full range of <b>Sint32</b>, you should use: <b></b>(<b>Sint32</b>)[SDL_rand_bits_r](SDL_rand_bits_r)(state)</p>
<p>There are no guarantees as to the quality of the random sequence produced, and this should not be used for security (cryptography, passwords) or where money is on the line (loot-boxes, casinos). There are many random number libraries available with different characteristics and you should pick one of those to meet any serious needs.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>state</i></dt> 
<dd>a pointer to the current random number state, this may not be NULL.</dd> 
<dt><i>n</i></dt> 
<dd>the number of possible outcomes. n must be positive.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a random value in the range of [0 .. n-1].</p>
 <h2>THREAD SAFETY</h2>
<p>This function is thread-safe, as long as the state pointer isn't shared between threads.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_rand</b>(3), <b>SDL_rand_bits_r</b>(3), <b>SDL_randf_r</b>(3)</p>
