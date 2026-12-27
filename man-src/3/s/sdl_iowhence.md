---
title: "SDL_IOWhence(3)"
name: "sdl_iowhence"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iowhence/"
description: "SDL_IOWhence – Possible whence values for SDL_IOStream seeking."
---

<p>SDL_IOWhence – Possible <b>whence</b> values for <b>SDL_IOStream</b> seeking.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
typedef enum SDL_IOWhence
{
    SDL_IO_SEEK_SET,  /**&lt; Seek from the beginning of data */
    SDL_IO_SEEK_CUR,  /**&lt; Seek relative to current read point */
    SDL_IO_SEEK_END   /**&lt; Seek relative to the end of data */
} SDL_IOWhence;</code></pre><h2>DESCRIPTION</h2>
<p>These map to the same &quot;whence&quot; concept that <b>fseek</b> or <b>lseek</b> use in the standard C runtime.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
