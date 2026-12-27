---
title: "SDL_Semaphore(3)"
name: "sdl_semaphore"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_semaphore/"
description: "SDL_Semaphore – A means to manage access to a resource, by count, between threads."
---

<p>SDL_Semaphore – A means to manage access to a resource, by count, between threads.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
typedef struct SDL_Semaphore SDL_Semaphore;</code></pre><h2>DESCRIPTION</h2>
<p>Semaphores (specifically, &quot;counting semaphores&quot;), let X number of threads request access at the same time, each thread granted access decrementing a counter. When the counter reaches zero, future requests block until a prior thread releases their request, incrementing the counter again.</p>
<p>Wikipedia has a thorough explanation of the concept:</p>
<p>https://en.wikipedia.org/wiki/Semaphore_(programming)</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
