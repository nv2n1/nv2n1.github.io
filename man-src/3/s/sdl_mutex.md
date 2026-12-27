---
title: "SDL_Mutex(3)"
name: "sdl_mutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mutex/"
description: "SDL_Mutex – A means to serialize access to a resource between threads."
---

<p>SDL_Mutex – A means to serialize access to a resource between threads.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
typedef struct SDL_Mutex SDL_Mutex;</code></pre><h2>DESCRIPTION</h2>
<p>Mutexes (short for &quot;mutual exclusion&quot;) are a synchronization primitive that allows exactly one thread to proceed at a time.</p>
<p>Wikipedia has a thorough explanation of the concept:</p>
<p>https://en.wikipedia.org/wiki/Mutex</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
