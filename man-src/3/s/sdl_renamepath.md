---
title: "SDL_RenamePath(3)"
name: "sdl_renamepath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renamepath/"
description: "SDL_RenamePath – Rename a file or directory."
---

<p>SDL_RenamePath – Rename a file or directory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
bool SDL_RenamePath(const char *oldpath, const char *newpath);</code></pre><h2>DESCRIPTION</h2>
<p>If the file at <b>newpath</b> already exists, it will be replaced.</p>
<p>Note that this will not copy files across filesystems/drives/volumes, as that is a much more complicated (and possibly time-consuming) operation.</p>
<p>Which is to say, if this function fails, <b>SDL_CopyFile</b>() to a temporary file in the same directory as <b>newpath</b>, then <b>SDL_RenamePath</b>() from the temporary file to <b>newpath</b> and <b>SDL_RemovePath</b>() on <b>oldpath</b> might work for files. Renaming a non-empty directory across filesystems is dramatically more complex, however.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>oldpath</i></dt> 
<dd>the old path.</dd> 
<dt><i>newpath</i></dt> 
<dd>the new path.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
