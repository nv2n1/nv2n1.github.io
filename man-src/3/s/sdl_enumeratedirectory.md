---
title: "SDL_EnumerateDirectory(3)"
name: "sdl_enumeratedirectory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_enumeratedirectory/"
description: "SDL_EnumerateDirectory – Enumerate a directory through a callback function."
---

<p>SDL_EnumerateDirectory – Enumerate a directory through a callback function.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
bool SDL_EnumerateDirectory(const char *path, SDL_EnumerateDirectoryCallback callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>This function provides every directory entry through an app-provided callback, called once for each directory entry, until all results have been provided or the callback returns either <b>SDL_ENUM_SUCCESS</b> or <b>SDL_ENUM_FAILURE</b>.</p>
<p>This will return false if there was a system problem in general, or if a callback returns <b>SDL_ENUM_FAILURE</b>. A successful return means a callback returned <b>SDL_ENUM_SUCCESS</b> to halt enumeration, or all directory entries were enumerated.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>path</i></dt> 
<dd>the path of the directory to enumerate.</dd> 
<dt><i>callback</i></dt> 
<dd>a function that is called for each entry in the directory.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer that is passed to <b>callback</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
