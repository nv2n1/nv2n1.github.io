---
title: "SDL_LoadFileAsync(3)"
name: "sdl_loadfileasync"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_loadfileasync/"
description: "SDL_LoadFileAsync – Load all the data from a file path, asynchronously."
---

<p>SDL_LoadFileAsync – Load all the data from a file path, asynchronously.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
bool SDL_LoadFileAsync(const char *file, SDL_AsyncIOQueue *queue, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns as quickly as possible; it does not wait for the read to complete. On a successful return, this work will continue in the background. If the work begins, even failure is asynchronous: a failing return value from this function only means the work couldn't start at all.</p>
<p>The data is allocated with a zero byte at the end (null terminated) for convenience. This extra byte is not included in <b>SDL_AsyncIOOutcome</b>'s bytes_transferred value.</p>
<p>This function will allocate the buffer to contain the file. It must be deallocated by calling <b>SDL_free</b>() on <b>SDL_AsyncIOOutcome</b>'s buffer field after completion.</p>
<p>An <b>SDL_AsyncIOQueue</b> must be specified. The newly-created task will be added to it when it completes its work.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>the path to read all available data from.</dd> 
<dt><i>queue</i></dt> 
<dd>a queue to add the new <b>SDL_AsyncIO</b> to.</dd> 
<dt><i>userdata</i></dt> 
<dd>an app-defined pointer that will be provided with the task results.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LoadFile_IO</b>(3)</p>
