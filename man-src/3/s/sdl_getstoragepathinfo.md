---
title: "SDL_GetStoragePathInfo(3)"
name: "sdl_getstoragepathinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getstoragepathinfo/"
description: "SDL_GetStoragePathInfo – Get information about a filesystem path in a storage container."
---

<p>SDL_GetStoragePathInfo – Get information about a filesystem path in a storage container.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
bool SDL_GetStoragePathInfo(SDL_Storage *storage, const char *path, SDL_PathInfo *info);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>storage</i></dt> 
<dd>a storage container.</dd> 
<dt><i>path</i></dt> 
<dd>the path to query.</dd> 
<dt><i>info</i></dt> 
<dd>a pointer filled in with information about the path, or NULL to check for the existence of a file.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false if the file doesn't exist, or another failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StorageReady</b>(3)</p>
