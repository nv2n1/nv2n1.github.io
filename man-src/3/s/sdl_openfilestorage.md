---
title: "SDL_OpenFileStorage(3)"
name: "sdl_openfilestorage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_openfilestorage/"
description: "SDL_OpenFileStorage – Opens up a container for local filesystem storage."
---

<p>SDL_OpenFileStorage – Opens up a container for local filesystem storage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
SDL_Storage * SDL_OpenFileStorage(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>This is provided for development and tools. Portable applications should use <b>SDL_OpenTitleStorage</b>() for access to game data and <b>SDL_OpenUserStorage</b>() for access to user data.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>path</i></dt> 
<dd>the base path prepended to all storage paths, or NULL for no base path.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a filesystem storage container on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseStorage</b>(3), <b>SDL_GetStorageFileSize</b>(3), <b>SDL_GetStorageSpaceRemaining</b>(3), <b>SDL_OpenTitleStorage</b>(3), <b>SDL_OpenUserStorage</b>(3), <b>SDL_ReadStorageFile</b>(3), <b>SDL_WriteStorageFile</b>(3)</p>
