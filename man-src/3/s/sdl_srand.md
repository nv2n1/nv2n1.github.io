---
title: "SDL_srand(3)"
name: "sdl_srand"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_srand/"
description: "SDL_srand – Seeds the pseudo-random number generator."
---

<p>SDL_srand – Seeds the pseudo-random number generator.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void SDL_srand(Uint64 seed);</code></pre><h2>DESCRIPTION</h2>
<p>Reusing the seed number will cause <b>SDL_rand</b>() to repeat the same stream of 'random' numbers.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>seed</i></dt> 
<dd>the value to use as a random number seed, or 0 to use <b>SDL_GetPerformanceCounter</b>().  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This should be called on the same thread that calls <b>SDL_rand</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_rand</b>(3), <b>SDL_rand_bits</b>(3), <b>SDL_randf</b>(3)</p>
