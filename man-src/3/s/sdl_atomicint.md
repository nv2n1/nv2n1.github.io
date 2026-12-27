---
title: "SDL_AtomicInt(3)"
name: "sdl_atomicint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_atomicint/"
description: "SDL_AtomicInt – A type representing an atomic integer value."
---

<p>SDL_AtomicInt – A type representing an atomic integer value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
typedef struct SDL_AtomicInt { int value; } SDL_AtomicInt;</code></pre><h2>DESCRIPTION</h2>
<p>This can be used to manage a value that is synchronized across multiple CPUs without a race condition; when an app sets a value with <b>SDL_SetAtomicInt</b> all other threads, regardless of the CPU it is running on, will see that value when retrieved with <b>SDL_GetAtomicInt</b>, regardless of CPU caches, etc.</p>
<p>This is also useful for atomic compare-and-swap operations: a thread can change the value as long as its current value matches expectations. When done in a loop, one can guarantee data consistency across threads without a lock (but the usual warnings apply: if you don't know what you're doing, or you don't do it carefully, you can confidently cause any number of disasters with this, so in most cases, you _should_ use a mutex instead of this!).</p>
<p>This is a struct so people don't accidentally use numeric operations on it directly. You have to use SDL atomic functions.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CompareAndSwapAtomicInt</b>(3), <b>SDL_GetAtomicInt</b>(3), <b>SDL_SetAtomicInt</b>(3), <b>SDL_AddAtomicInt</b>(3)</p>
