---
title: "SDL_CopyFile(3)"
name: "sdl_copyfile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_copyfile/"
description: "SDL_CopyFile – Copy a file."
---

<p>SDL_CopyFile – Copy a file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
bool SDL_CopyFile(const char *oldpath, const char *newpath);</code></pre><h2>DESCRIPTION</h2>
<p>If the file at <b>newpath</b> already exists, it will be overwritten with the contents of the file at <b>oldpath</b>.</p>
<p>This function will block until the copy is complete, which might be a significant time for large files on slow disks. On some platforms, the copy can be handed off to the OS itself, but on others SDL might just open both paths, and read from one and write to the other.</p>
<p>Note that this is not an atomic operation! If something tries to read from <b>newpath</b> while the copy is in progress, it will see an incomplete copy of the data, and if the calling thread terminates (or the power goes out) during the copy, <b>newpath</b>'s previous contents will be gone, replaced with an incomplete copy of the data. To avoid this risk, it is recommended that the app copy to a temporary file in the same directory as <b>newpath</b>, and if the copy is successful, use <b>SDL_RenamePath</b>() to replace <b>newpath</b> with the temporary file. This will ensure that reads of <b>newpath</b> will either see a complete copy of the data, or it will see the pre-copy state of <b>newpath</b>.</p>
<p>This function attempts to synchronize the newly-copied data to disk before returning, if the platform allows it, so that the renaming trick will not have a problem in a system crash or power failure, where the file could be renamed but the contents never made it from the system file cache to the physical disk.</p>
<p>If the copy fails for any reason, the state of <b>newpath</b> is undefined. It might be half a copy, it might be the untouched data of what was already there, or it might be a zero-byte file, etc.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>oldpath</i></dt> 
<dd>the old path.</dd> 
<dt><i>newpath</i></dt> 
<dd>the new path.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, but this operation is not atomic, so the app might need to protect access to specific paths from other threads if appropriate.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
