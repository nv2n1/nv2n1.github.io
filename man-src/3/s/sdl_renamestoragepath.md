---
title: "SDL_RenameStoragePath(3)"
name: "sdl_renamestoragepath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renamestoragepath/"
description: "SDL_RenameStoragePath – Rename a file or directory in a writable storage container."
---

<p>SDL_RenameStoragePath – Rename a file or directory in a writable storage container.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
bool SDL_RenameStoragePath(SDL_Storage *storage, const char *oldpath, const char *newpath);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>storage</i></dt> 
<dd>a storage container.</dd> 
<dt><i>oldpath</i></dt> 
<dd>the old path.</dd> 
<dt><i>newpath</i></dt> 
<dd>the new path.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StorageReady</b>(3)</p>
