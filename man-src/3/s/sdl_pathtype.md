---
title: "SDL_PathType(3)"
name: "sdl_pathtype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pathtype/"
description: "SDL_PathType – Types of filesystem entries."
---

<p>SDL_PathType – Types of filesystem entries.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
typedef enum SDL_PathType
{
    SDL_PATHTYPE_NONE,      /**&lt; path does not exist */
    SDL_PATHTYPE_FILE,      /**&lt; a normal file */
    SDL_PATHTYPE_DIRECTORY, /**&lt; a directory */
    SDL_PATHTYPE_OTHER      /**&lt; something completely different like a device node (not a symlink, those are always followed) */
} SDL_PathType;</code></pre><h2>DESCRIPTION</h2>
<p>Note that there may be other sorts of items on a filesystem: devices, named pipes, etc. They are currently reported as <b>SDL_PATHTYPE_OTHER</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_PathInfo</b>(3type)</p>
