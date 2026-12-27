---
title: "SDL_RemoveStoragePath(3)"
name: "sdl_removestoragepath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_removestoragepath/"
description: "SDL_RemoveStoragePath – Remove a file or an empty directory in a writable storage container."
---

<p>SDL_RemoveStoragePath – Remove a file or an empty directory in a writable storage container.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
bool SDL_RemoveStoragePath(SDL_Storage *storage, const char *path);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>storage</i></dt> 
<dd>a storage container.</dd> 
<dt><i>path</i></dt> 
<dd>the path to remove from the filesystem.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StorageReady</b>(3)</p>
