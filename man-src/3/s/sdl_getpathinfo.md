---
title: "SDL_GetPathInfo(3)"
name: "sdl_getpathinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getpathinfo/"
description: "SDL_GetPathInfo – Get information about a filesystem path."
---

<p>SDL_GetPathInfo – Get information about a filesystem path.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
bool SDL_GetPathInfo(const char *path, SDL_PathInfo *info);</code></pre><h2>DESCRIPTION</h2>
<p>Symlinks, on filesystems that support them, are always followed, so you will always get information on what the symlink eventually points to, and not the symlink itself.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>path</i></dt> 
<dd>the path to query.</dd> 
<dt><i>info</i></dt> 
<dd>a pointer filled in with information about the path, or NULL to check for the existence of a file.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false if the file doesn't exist, or another failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
