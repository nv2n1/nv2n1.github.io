---
title: "SDL_CreateStorageDirectory(3)"
name: "sdl_createstoragedirectory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createstoragedirectory/"
description: "SDL_CreateStorageDirectory – Create a directory in a writable storage container."
---

<p>SDL_CreateStorageDirectory – Create a directory in a writable storage container.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
bool SDL_CreateStorageDirectory(SDL_Storage *storage, const char *path);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>storage</i></dt> 
<dd>a storage container.</dd> 
<dt><i>path</i></dt> 
<dd>the path of the directory to create.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StorageReady</b>(3)</p>
