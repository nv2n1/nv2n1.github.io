---
title: "SDL_rand(3)"
name: "sdl_rand"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rand/"
description: "SDL_rand – Generate a pseudo-random number less than n for positive n"
---

<p>SDL_rand – Generate a pseudo-random number less than n for positive n</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
Sint32 SDL_rand(Sint32 n);</code></pre><h2>DESCRIPTION</h2>
<p>The method used is faster and of better quality than <b>rand() % n</b>. Odds are roughly 99.9% even for n = 1 million. Evenness is better for smaller n, and much worse as n gets bigger.</p>
<p>Example: to simulate a d6 use <b>SDL_rand(6) + 1</b> The +1 converts 0..5 to 1..6</p>
<p>If you want to generate a pseudo-random number in the full range of <b>Sint32</b>, you should use: <b></b>(<b>Sint32</b>)[SDL_rand_bits](SDL_rand_bits)()</p>
<p>If you want reproducible output, be sure to initialize with <b>SDL_srand</b>() first.</p>
<p>There are no guarantees as to the quality of the random sequence produced, and this should not be used for security (cryptography, passwords) or where money is on the line (loot-boxes, casinos). There are many random number libraries available with different characteristics and you should pick one of those to meet any serious needs.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>n</i></dt> 
<dd>the number of possible outcomes. n must be positive.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a random value in the range of [0 .. n-1].</p>
 <h2>THREAD SAFETY</h2>
<p>All calls should be made from a single thread</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_srand</b>(3), <b>SDL_randf</b>(3)</p>
