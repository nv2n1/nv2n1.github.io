---
title: "SDL_LogPriority(3)"
name: "sdl_logpriority"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_logpriority/"
description: "SDL_LogPriority – The predefined log priorities"
---

<p>SDL_LogPriority – The predefined log priorities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_log.h&gt;
typedef enum SDL_LogPriority
{
    SDL_LOG_PRIORITY_INVALID,
    SDL_LOG_PRIORITY_TRACE,
    SDL_LOG_PRIORITY_VERBOSE,
    SDL_LOG_PRIORITY_DEBUG,
    SDL_LOG_PRIORITY_INFO,
    SDL_LOG_PRIORITY_WARN,
    SDL_LOG_PRIORITY_ERROR,
    SDL_LOG_PRIORITY_CRITICAL,
    SDL_LOG_PRIORITY_COUNT
} SDL_LogPriority;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
