---
title: "SDL_EnumerateStorageDirectory(3)"
name: "sdl_enumeratestoragedirectory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_enumeratestoragedirectory/"
description: "SDL_EnumerateStorageDirectory – Enumerate a directory in a storage container through a callback function."
---

<p>SDL_EnumerateStorageDirectory – Enumerate a directory in a storage container through a callback function.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
bool SDL_EnumerateStorageDirectory(SDL_Storage *storage, const char *path, SDL_EnumerateDirectoryCallback callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>This function provides every directory entry through an app-provided callback, called once for each directory entry, until all results have been provided or the callback returns either <b>SDL_ENUM_SUCCESS</b> or <b>SDL_ENUM_FAILURE</b>.</p>
<p>This will return false if there was a system problem in general, or if a callback returns <b>SDL_ENUM_FAILURE</b>. A successful return means a callback returned <b>SDL_ENUM_SUCCESS</b> to halt enumeration, or all directory entries were enumerated.</p>
<p>If <b>path</b> is NULL, this is treated as a request to enumerate the root of the storage container's tree. An empty string also works for this.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>storage</i></dt> 
<dd>a storage container.</dd> 
<dt><i>path</i></dt> 
<dd>the path of the directory to enumerate, or NULL for the root.</dd> 
<dt><i>callback</i></dt> 
<dd>a function that is called for each entry in the directory.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer that is passed to <b>callback</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StorageReady</b>(3)</p>
