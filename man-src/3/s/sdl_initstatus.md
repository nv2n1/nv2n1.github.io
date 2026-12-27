---
title: "SDL_InitStatus(3)"
name: "sdl_initstatus"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_initstatus/"
description: "SDL_InitStatus – The current status of an SDL_InitState structure."
---

<p>SDL_InitStatus – The current status of an <b>SDL_InitState</b> structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
typedef enum SDL_InitStatus
{
    SDL_INIT_STATUS_UNINITIALIZED,
    SDL_INIT_STATUS_INITIALIZING,
    SDL_INIT_STATUS_INITIALIZED,
    SDL_INIT_STATUS_UNINITIALIZING
} SDL_InitStatus;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
