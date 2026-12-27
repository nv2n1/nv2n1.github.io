---
title: "SDL_PathInfo(3)"
name: "sdl_pathinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pathinfo/"
description: "SDL_PathInfo – Information about a path on the filesystem."
---

<p>SDL_PathInfo – Information about a path on the filesystem.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
typedef struct SDL_PathInfo
{
    SDL_PathType type;      /**&lt; the path type */
    Uint64 size;            /**&lt; the file size in bytes */
    SDL_Time create_time;   /**&lt; the time when the path was created */
    SDL_Time modify_time;   /**&lt; the last time the path was modified */
    SDL_Time access_time;   /**&lt; the last time the path was read */
} SDL_PathInfo;</code></pre><h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetPathInfo</b>(3), <b>SDL_GetStoragePathInfo</b>(3)</p>
