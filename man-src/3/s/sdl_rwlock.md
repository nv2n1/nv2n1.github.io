---
title: "SDL_RWLock(3)"
name: "sdl_rwlock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rwlock/"
description: "SDL_RWLock – A mutex that allows read-only threads to run in parallel."
---

<p>SDL_RWLock – A mutex that allows read-only threads to run in parallel.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
typedef struct SDL_RWLock SDL_RWLock;</code></pre><h2>DESCRIPTION</h2>
<p>A rwlock is roughly the same concept as <b>SDL_Mutex</b>, but allows threads that request read-only access to all hold the lock at the same time. If a thread requests write access, it will block until all read-only threads have released the lock, and no one else can hold the thread (for reading or writing) at the same time as the writing thread.</p>
<p>This can be more efficient in cases where several threads need to access data frequently, but changes to that data are rare.</p>
<p>There are other rules that apply to rwlocks that don't apply to mutexes, about how threads are scheduled and when they can be recursively locked. These are documented in the other rwlock functions.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
