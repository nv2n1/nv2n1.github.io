---
title: "SDL_CreateDirectory(3)"
name: "sdl_createdirectory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createdirectory/"
description: "SDL_CreateDirectory – Create a directory, and any missing parent directories."
---

<p>SDL_CreateDirectory – Create a directory, and any missing parent directories.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
bool SDL_CreateDirectory(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>This reports success if <b>path</b> already exists as a directory.</p>
<p>If parent directories are missing, it will also create them. Note that if this fails, it will not remove any parent directories it already made.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>path</i></dt> 
<dd>the path of the directory to create.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
