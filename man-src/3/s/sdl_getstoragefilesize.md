---
title: "SDL_GetStorageFileSize(3)"
name: "sdl_getstoragefilesize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getstoragefilesize/"
description: "SDL_GetStorageFileSize – Query the size of a file within a storage container."
---

<p>SDL_GetStorageFileSize – Query the size of a file within a storage container.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
bool SDL_GetStorageFileSize(SDL_Storage *storage, const char *path, Uint64 *length);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>storage</i></dt> 
<dd>a storage container to query.</dd> 
<dt><i>path</i></dt> 
<dd>the relative path of the file to query.</dd> 
<dt><i>length</i></dt> 
<dd>a pointer to be filled with the file's length.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the file could be queried or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ReadStorageFile</b>(3), <b>SDL_StorageReady</b>(3)</p>
