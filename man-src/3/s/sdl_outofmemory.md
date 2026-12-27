---
title: "SDL_OutOfMemory(3)"
name: "sdl_outofmemory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_outofmemory/"
description: "SDL_OutOfMemory – Set an error indicating that memory allocation failed."
---

<p>SDL_OutOfMemory – Set an error indicating that memory allocation failed.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_error.h&gt;
bool SDL_OutOfMemory(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function does not do any memory allocation.</p>
 <h2>RETURN VALUE</h2>
<p>Returns false.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
