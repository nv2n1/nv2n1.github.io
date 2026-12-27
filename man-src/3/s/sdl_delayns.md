---
title: "SDL_DelayNS(3)"
name: "sdl_delayns"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_delayns/"
description: "SDL_DelayNS – Wait a specified number of nanoseconds before returning."
---

<p>SDL_DelayNS – Wait a specified number of nanoseconds before returning.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
void SDL_DelayNS(Uint64 ns);</code></pre><h2>DESCRIPTION</h2>
<p>This function waits a specified number of nanoseconds before returning. It waits at least the specified time, but possibly longer due to OS scheduling.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>ns</i></dt> 
<dd>the number of nanoseconds to delay.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_delay/">SDL_Delay</a></b>(3), <b>SDL_DelayPrecise</b>(3)</p>
