---
title: "SDL_WriteStorageFile(3)"
name: "sdl_writestoragefile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_writestoragefile/"
description: "SDL_WriteStorageFile – Synchronously write a file from client memory into a storage container."
---

<p>SDL_WriteStorageFile – Synchronously write a file from client memory into a storage container.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
bool SDL_WriteStorageFile(SDL_Storage *storage, const char *path, const void *source, Uint64 length);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>storage</i></dt> 
<dd>a storage container to write to.</dd> 
<dt><i>path</i></dt> 
<dd>the relative path of the file to write.</dd> 
<dt><i>source</i></dt> 
<dd>a client-provided buffer to write from.</dd> 
<dt><i>length</i></dt> 
<dd>the length of the source buffer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the file was written or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetStorageSpaceRemaining</b>(3), <b>SDL_ReadStorageFile</b>(3), <b>SDL_StorageReady</b>(3)</p>
