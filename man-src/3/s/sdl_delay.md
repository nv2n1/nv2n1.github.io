---
title: "sdl_delay(3)"
name: "sdl_delay"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_delay/"
description: "SDL_Delay – Wait a specified number of milliseconds before returning."
---

<p>SDL_Delay – Wait a specified number of milliseconds before returning.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
void SDL_Delay(Uint32 ms);</code></pre><h2>DESCRIPTION</h2>
<p>This function waits a specified number of milliseconds before returning. It waits at least the specified time, but possibly longer due to OS scheduling.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>ms</i></dt> 
<dd>the number of milliseconds to delay.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DelayNS</b>(3), <b>SDL_DelayPrecise</b>(3)</p>
