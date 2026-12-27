---
title: "SDL_randf(3)"
name: "sdl_randf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_randf/"
description: "SDL_randf – Generate a uniform pseudo-random floating point number less than 1.0"
---

<p>SDL_randf – Generate a uniform pseudo-random floating point number less than 1.0</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_randf(void);</code></pre><h2>DESCRIPTION</h2>
<p>If you want reproducible output, be sure to initialize with <b>SDL_srand</b>() first.</p>
<p>There are no guarantees as to the quality of the random sequence produced, and this should not be used for security (cryptography, passwords) or where money is on the line (loot-boxes, casinos). There are many random number libraries available with different characteristics and you should pick one of those to meet any serious needs.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a random value in the range of [0.0, 1.0).</p>
 <h2>THREAD SAFETY</h2>
<p>All calls should be made from a single thread</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_srand</b>(3), <b>SDL_rand</b>(3)</p>
