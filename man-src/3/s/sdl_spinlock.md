---
title: "SDL_SpinLock(3)"
name: "sdl_spinlock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_spinlock/"
description: "SDL_SpinLock – An atomic spinlock."
---

<p>SDL_SpinLock – An atomic spinlock.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
typedef int SDL_SpinLock;</code></pre><h2>DESCRIPTION</h2>
<p>The atomic locks are efficient spinlocks using CPU instructions, but are vulnerable to starvation and can spin forever if a thread holding a lock has been terminated. For this reason you should minimize the code executed inside an atomic lock and never do expensive things like API or system calls while holding them.</p>
<p>They are also vulnerable to starvation if the thread holding the lock is lower priority than other threads and doesn't get scheduled. In general you should use mutexes instead, since they have better performance and contention behavior.</p>
<p>The atomic locks are not safe to lock recursively.</p>
<p>Porting Note: The spin lock functions and type are required and can not be emulated because they are used in the atomic emulation code.</p>
