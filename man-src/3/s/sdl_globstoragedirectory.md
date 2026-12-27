---
title: "SDL_GlobStorageDirectory(3)"
name: "sdl_globstoragedirectory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_globstoragedirectory/"
description: "SDL_GlobStorageDirectory – Enumerate a directory tree, filtered by pattern, and return a list."
---

<p>SDL_GlobStorageDirectory – Enumerate a directory tree, filtered by pattern, and return a list.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
char ** SDL_GlobStorageDirectory(SDL_Storage *storage, const char *path, const char *pattern, SDL_GlobFlags flags, int *count);</code></pre><h2>DESCRIPTION</h2>
<p>Files are filtered out if they don't match the string in <b>pattern</b>, which may contain wildcard characters <b>*</b> (match everything) and <b>?</b> (match one character). If pattern is NULL, no filtering is done and all results are returned. Subdirectories are permitted, and are specified with a path separator of '/'. Wildcard characters <b>*</b> and <b>?</b> never match a path separator.</p>
<p><b>flags</b> may be set to <b>SDL_GLOB_CASEINSENSITIVE</b> to make the pattern matching case-insensitive.</p>
<p>The returned array is always NULL-terminated, for your iterating convenience, but if <b>count</b> is non-NULL, on return it will contain the number of items in the array, not counting the NULL terminator.</p>
<p>If <b>path</b> is NULL, this is treated as a request to enumerate the root of the storage container's tree. An empty string also works for this.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>storage</i></dt> 
<dd>a storage container.</dd> 
<dt><i>path</i></dt> 
<dd>the path of the directory to enumerate, or NULL for the root.</dd> 
<dt><i>pattern</i></dt> 
<dd>the pattern that files in the directory must match. Can be NULL.</dd> 
<dt><i>flags</i></dt> 
<dd> <p><b>SDL_GLOB_*</b> bitflags that affect this search.</p> </dd> 
<dt><i>count</i></dt> 
<dd>on return, will be set to the number of items in the returned array. Can be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an array of strings on success or NULL on failure; call <b>SDL_GetError</b>() for more information. The caller should pass the returned pointer to <b>SDL_free</b> when done with it. This is a single allocation that should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, assuming the <b>storage</b> object is thread-safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
