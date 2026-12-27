---
title: "SDL_ReadStorageFile(3)"
name: "sdl_readstoragefile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_readstoragefile/"
description: "SDL_ReadStorageFile – Synchronously read a file from a storage container into a client-provided buffer."
---

<p>SDL_ReadStorageFile – Synchronously read a file from a storage container into a client-provided buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
bool SDL_ReadStorageFile(SDL_Storage *storage, const char *path, void *destination, Uint64 length);</code></pre><h2>DESCRIPTION</h2>
<p>The value of <b>length</b> must match the length of the file exactly; call <b>SDL_GetStorageFileSize</b>() to get this value. This behavior may be relaxed in a future release.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>storage</i></dt> 
<dd>a storage container to read from.</dd> 
<dt><i>path</i></dt> 
<dd>the relative path of the file to read.</dd> 
<dt><i>destination</i></dt> 
<dd>a client-provided buffer to read the file into.</dd> 
<dt><i>length</i></dt> 
<dd>the length of the destination buffer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the file was read or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetStorageFileSize</b>(3), <b>SDL_StorageReady</b>(3), <b>SDL_WriteStorageFile</b>(3)</p>
