---
title: "SDL_AsyncIOTaskType(3)"
name: "sdl_asynciotasktype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_asynciotasktype/"
description: "SDL_AsyncIOTaskType – Types of asynchronous I/O tasks."
---

<p>SDL_AsyncIOTaskType – Types of asynchronous I/O tasks.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
typedef enum SDL_AsyncIOTaskType
{
    SDL_ASYNCIO_TASK_READ,   /**&lt; A read operation. */
    SDL_ASYNCIO_TASK_WRITE,  /**&lt; A write operation. */
    SDL_ASYNCIO_TASK_CLOSE   /**&lt; A close operation. */
} SDL_AsyncIOTaskType;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
