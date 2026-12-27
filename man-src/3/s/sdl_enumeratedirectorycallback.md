---
title: "SDL_EnumerateDirectoryCallback(3)"
name: "sdl_enumeratedirectorycallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_enumeratedirectorycallback/"
description: "SDL_EnumerateDirectoryCallback – Callback for directory enumeration."
---

<p>SDL_EnumerateDirectoryCallback – Callback for directory enumeration.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
typedef SDL_EnumerationResult (SDLCALL *SDL_EnumerateDirectoryCallback)(void *userdata, const char *dirname, const char *fname);</code></pre><h2>DESCRIPTION</h2>
<p>Enumeration of directory entries will continue until either all entries have been provided to the callback, or the callback has requested a stop through its return value.</p>
<p>Returning <b>SDL_ENUM_CONTINUE</b> will let enumeration proceed, calling the callback with further entries. <b>SDL_ENUM_SUCCESS</b> and <b>SDL_ENUM_FAILURE</b> will terminate the enumeration early, and dictate the return value of the enumeration function itself.</p>
<p><b>dirname</b> is guaranteed to end with a path separator ('\\' on Windows, '/' on most other platforms).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an app-controlled pointer that is passed to the callback.</dd> 
<dt><i>dirname</i></dt> 
<dd>the directory that is being enumerated.</dd> 
<dt><i>fname</i></dt> 
<dd>the next entry in the enumeration.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns how the enumeration should proceed.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_EnumerateDirectory</b>(3)</p>
