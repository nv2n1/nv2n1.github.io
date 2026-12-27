---
title: "SDL_CloseAsyncIO(3)"
name: "sdl_closeasyncio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_closeasyncio/"
description: "SDL_CloseAsyncIO – Close and free any allocated resources for an async I/O object."
---

<p>SDL_CloseAsyncIO – Close and free any allocated resources for an async I/O object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
bool SDL_CloseAsyncIO(SDL_AsyncIO *asyncio, bool flush, SDL_AsyncIOQueue *queue, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>Closing a file is _also_ an asynchronous task! If a write failure were to happen during the closing process, for example, the task results will report it as usual.</p>
<p>Closing a file that has been written to does not guarantee the data has made it to physical media; it may remain in the operating system's file cache, for later writing to disk. This means that a successfully-closed file can be lost if the system crashes or loses power in this small window. To prevent this, call this function with the <b>flush</b> parameter set to true. This will make the operation take longer, and perhaps increase system load in general, but a successful result guarantees that the data has made it to physical storage. Don't use this for temporary files, caches, and unimportant data, and definitely use it for crucial irreplaceable files, like game saves.</p>
<p>This function guarantees that the close will happen after any other pending tasks to <b>asyncio</b>, so it's safe to open a file, start several operations, close the file immediately, then check for all results later. This function will not block until the tasks have completed.</p>
<p>Once this function returns true, <b>asyncio</b> is no longer valid, regardless of any future outcomes. Any completed tasks might still contain this pointer in their <b>SDL_AsyncIOOutcome</b> data, in case the app was using this value to track information, but it should not be used again.</p>
<p>If this function returns false, the close wasn't started at all, and it's safe to attempt to close again later.</p>
<p>An <b>SDL_AsyncIOQueue</b> must be specified. The newly-created task will be added to it when it completes its work.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>asyncio</i></dt> 
<dd>a pointer to an <b>SDL_AsyncIO</b> structure to close.</dd> 
<dt><i>flush</i></dt> 
<dd>true if data should sync to disk before the task completes.</dd> 
<dt><i>queue</i></dt> 
<dd>a queue to add the new <b>SDL_AsyncIO</b> to.</dd> 
<dt><i>userdata</i></dt> 
<dd>an app-defined pointer that will be provided with the task results.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, but two threads should not attempt to close the same object.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
