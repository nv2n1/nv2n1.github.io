---
title: "SDL_IOStatus(3)"
name: "sdl_iostatus"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iostatus/"
description: "SDL_IOStatus – SDL_IOStream status, set by a read or write operation."
---

<p>SDL_IOStatus – <b>SDL_IOStream</b> status, set by a read or write operation.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
typedef enum SDL_IOStatus
{
    SDL_IO_STATUS_READY,     /**&lt; Everything is ready (no errors and not EOF). */
    SDL_IO_STATUS_ERROR,     /**&lt; Read or write I/O error */
    SDL_IO_STATUS_EOF,       /**&lt; End of file */
    SDL_IO_STATUS_NOT_READY, /**&lt; Non blocking I/O, not ready */
    SDL_IO_STATUS_READONLY,  /**&lt; Tried to write a read-only buffer */
    SDL_IO_STATUS_WRITEONLY  /**&lt; Tried to read a write-only buffer */
} SDL_IOStatus;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
