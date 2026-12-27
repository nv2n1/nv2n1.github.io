---
title: "SDL_AsyncIOResult(3)"
name: "sdl_asyncioresult"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_asyncioresult/"
description: "SDL_AsyncIOResult – Possible outcomes of an asynchronous I/O task."
---

<p>SDL_AsyncIOResult – Possible outcomes of an asynchronous I/O task.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
typedef enum SDL_AsyncIOResult
{
    SDL_ASYNCIO_COMPLETE,  /**&lt; request was completed without error */
    SDL_ASYNCIO_FAILURE,   /**&lt; request failed for some reason; check SDL_GetError()! */
    SDL_ASYNCIO_CANCELED   /**&lt; request was canceled before completing. */
} SDL_AsyncIOResult;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
