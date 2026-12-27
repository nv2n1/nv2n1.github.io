---
title: "SDL_RemovePath(3)"
name: "sdl_removepath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_removepath/"
description: "SDL_RemovePath – Remove a file or an empty directory."
---

<p>SDL_RemovePath – Remove a file or an empty directory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
bool SDL_RemovePath(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>Directories that are not empty will fail; this function will not recursely delete directory trees.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>path</i></dt> 
<dd>the path to remove from the filesystem.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
