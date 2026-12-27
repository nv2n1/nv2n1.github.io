---
title: "SDL_OpenTitleStorage(3)"
name: "sdl_opentitlestorage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_opentitlestorage/"
description: "SDL_OpenTitleStorage – Opens up a read-only container for the application's filesystem."
---

<p>SDL_OpenTitleStorage – Opens up a read-only container for the application's filesystem.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
SDL_Storage * SDL_OpenTitleStorage(const char *override, SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>By default, <b>SDL_OpenTitleStorage</b> uses the generic storage implementation. When the path override is not provided, the generic implementation will use the output of <b>SDL_GetBasePath</b> as the base path.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>override</i></dt> 
<dd>a path to override the backend's default title root.</dd> 
<dt><i>props</i></dt> 
<dd>a property list that may contain backend-specific information.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a title storage container on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseStorage</b>(3), <b>SDL_GetStorageFileSize</b>(3), <b>SDL_OpenUserStorage</b>(3), <b>SDL_ReadStorageFile</b>(3)</p>
