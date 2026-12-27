---
title: "SDL_OpenStorage(3)"
name: "sdl_openstorage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_openstorage/"
description: "SDL_OpenStorage – Opens up a container using a client-provided storage interface."
---

<p>SDL_OpenStorage – Opens up a container using a client-provided storage interface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
SDL_Storage * SDL_OpenStorage(const SDL_StorageInterface *iface, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>Applications do not need to use this function unless they are providing their own <b>SDL_Storage</b> implementation. If you just need an <b>SDL_Storage</b>, you should use the built-in implementations in SDL, like <b>SDL_OpenTitleStorage</b>() or <b>SDL_OpenUserStorage</b>().</p>
<p>This function makes a copy of <b>iface</b> and the caller does not need to keep it around after this call.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>iface</i></dt> 
<dd>the interface that implements this storage, initialized using <b>SDL_INIT_INTERFACE</b>().  </dd> 
<dt><i>userdata</i></dt> 
<dd>the pointer that will be passed to the interface functions.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a storage container on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseStorage</b>(3), <b>SDL_GetStorageFileSize</b>(3), <b>SDL_GetStorageSpaceRemaining</b>(3), <b>SDL_INIT_INTERFACE</b>(3), <b>SDL_ReadStorageFile</b>(3), <b>SDL_StorageReady</b>(3), <b>SDL_WriteStorageFile</b>(3)</p>
