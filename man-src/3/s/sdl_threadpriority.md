---
title: "SDL_ThreadPriority(3)"
name: "sdl_threadpriority"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_threadpriority/"
description: "SDL_ThreadPriority – The SDL thread priority."
---

<p>SDL_ThreadPriority – The SDL thread priority.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
typedef enum SDL_ThreadPriority {
    SDL_THREAD_PRIORITY_LOW,
    SDL_THREAD_PRIORITY_NORMAL,
    SDL_THREAD_PRIORITY_HIGH,
    SDL_THREAD_PRIORITY_TIME_CRITICAL
} SDL_ThreadPriority;</code></pre><h2>DESCRIPTION</h2>
<p>SDL will make system changes as necessary in order to apply the thread priority. Code which attempts to control thread state related to priority should be aware that calling <b>SDL_SetCurrentThreadPriority</b> may alter such state. <b>SDL_HINT_THREAD_PRIORITY_POLICY</b> can be used to control aspects of this behavior.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
