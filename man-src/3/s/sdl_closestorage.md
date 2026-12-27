---
title: "SDL_CloseStorage(3)"
name: "sdl_closestorage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_closestorage/"
description: "SDL_CloseStorage – Closes and frees a storage container."
---

<p>SDL_CloseStorage – Closes and frees a storage container.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
bool SDL_CloseStorage(SDL_Storage *storage);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>storage</i></dt> 
<dd>a storage container to close.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the container was freed with no errors, false otherwise; call <b>SDL_GetError</b>() for more information. Even if the function returns an error, the container data will be freed; the error is only for informational purposes.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenFileStorage</b>(3), <b>SDL_OpenStorage</b>(3), <b>SDL_OpenTitleStorage</b>(3), <b>SDL_OpenUserStorage</b>(3)</p>
