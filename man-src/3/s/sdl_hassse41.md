---
title: "SDL_HasSSE41(3)"
name: "sdl_hassse41"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hassse41/"
description: "SDL_HasSSE41 – Determine whether the CPU has SSE4.1 features."
---

<p>SDL_HasSSE41 – Determine whether the CPU has SSE4.1 features.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_cpuinfo.h&gt;
bool SDL_HasSSE41(void);</code></pre><h2>DESCRIPTION</h2>
<p>This always returns false on CPUs that aren't using Intel instruction sets.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true if the CPU has SSE4.1 features or false if not.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HasSSE</b>(3), <b>SDL_HasSSE2</b>(3), <b>SDL_HasSSE3</b>(3), <b>SDL_HasSSE42</b>(3)</p>
