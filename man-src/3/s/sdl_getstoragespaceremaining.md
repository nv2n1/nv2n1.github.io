---
title: "SDL_GetStorageSpaceRemaining(3)"
name: "sdl_getstoragespaceremaining"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getstoragespaceremaining/"
description: "SDL_GetStorageSpaceRemaining – Queries the remaining space in a storage container."
---

<p>SDL_GetStorageSpaceRemaining – Queries the remaining space in a storage container.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
Uint64 SDL_GetStorageSpaceRemaining(SDL_Storage *storage);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>storage</i></dt> 
<dd>a storage container to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the amount of remaining space, in bytes.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StorageReady</b>(3), <b>SDL_WriteStorageFile</b>(3)</p>
