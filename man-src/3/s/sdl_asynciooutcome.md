---
title: "SDL_AsyncIOOutcome(3)"
name: "sdl_asynciooutcome"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_asynciooutcome/"
description: "SDL_AsyncIOOutcome – Information about a completed asynchronous I/O request."
---

<p>SDL_AsyncIOOutcome – Information about a completed asynchronous I/O request.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
typedef struct SDL_AsyncIOOutcome
{
    SDL_AsyncIO *asyncio;   /**&lt; what generated this task. This pointer will be invalid if it was closed! */
    SDL_AsyncIOTaskType type;  /**&lt; What sort of task was this? Read, write, etc? */
    SDL_AsyncIOResult result;  /**&lt; the result of the work (success, failure, cancellation). */
    void *buffer;  /**&lt; buffer where data was read/written. */
    Uint64 offset;  /**&lt; offset in the SDL_AsyncIO where data was read/written. */
    Uint64 bytes_requested;  /**&lt; number of bytes the task was to read/write. */
    Uint64 bytes_transferred;  /**&lt; actual number of bytes that were read/written. */
    void *userdata;    /**&lt; pointer provided by the app when starting the task */
} SDL_AsyncIOOutcome;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
