---
title: "SDL_HasSSE(3)"
name: "sdl_hassse"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hassse/"
description: "SDL_HasSSE – Determine whether the CPU has SSE features."
---

<p>SDL_HasSSE – Determine whether the CPU has SSE features.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_cpuinfo.h&gt;
bool SDL_HasSSE(void);</code></pre><h2>DESCRIPTION</h2>
<p>This always returns false on CPUs that aren't using Intel instruction sets.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true if the CPU has SSE features or false if not.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HasSSE2</b>(3), <b>SDL_HasSSE3</b>(3), <b>SDL_HasSSE41</b>(3), <b>SDL_HasSSE42</b>(3)</p>
