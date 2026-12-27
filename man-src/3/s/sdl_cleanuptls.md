---
title: "SDL_CleanupTLS(3)"
name: "sdl_cleanuptls"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_cleanuptls/"
description: "SDL_CleanupTLS – Cleanup all TLS data for this thread."
---

<p>SDL_CleanupTLS – Cleanup all TLS data for this thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
void SDL_CleanupTLS(void);</code></pre><h2>DESCRIPTION</h2>
<p>If you are creating your threads outside of SDL and then calling SDL functions, you should call this function before your thread exits, to properly clean up SDL memory.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
