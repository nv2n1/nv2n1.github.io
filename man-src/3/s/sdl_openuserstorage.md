---
title: "SDL_OpenUserStorage(3)"
name: "sdl_openuserstorage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_openuserstorage/"
description: "SDL_OpenUserStorage – Opens up a container for a user's unique read/write filesystem."
---

<p>SDL_OpenUserStorage – Opens up a container for a user's unique read/write filesystem.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
SDL_Storage * SDL_OpenUserStorage(const char *org, const char *app, SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>While title storage can generally be kept open throughout runtime, user storage should only be opened when the client is ready to read/write files. This allows the backend to properly batch file operations and flush them when the container has been closed; ensuring safe and optimal save I/O.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>org</i></dt> 
<dd>the name of your organization.</dd> 
<dt><i>app</i></dt> 
<dd>the name of your application.</dd> 
<dt><i>props</i></dt> 
<dd>a property list that may contain backend-specific information.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a user storage container on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseStorage</b>(3), <b>SDL_GetStorageFileSize</b>(3), <b>SDL_GetStorageSpaceRemaining</b>(3), <b>SDL_OpenTitleStorage</b>(3), <b>SDL_ReadStorageFile</b>(3), <b>SDL_StorageReady</b>(3), <b>SDL_WriteStorageFile</b>(3)</p>
