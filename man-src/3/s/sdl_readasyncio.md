---
title: "SDL_ReadAsyncIO(3)"
name: "sdl_readasyncio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_readasyncio/"
description: "SDL_ReadAsyncIO – Start an async read."
---

<p>SDL_ReadAsyncIO – Start an async read.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
bool SDL_ReadAsyncIO(SDL_AsyncIO *asyncio, void *ptr, Uint64 offset, Uint64 size, SDL_AsyncIOQueue *queue, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>This function reads up to <b>size</b> bytes from <b>offset</b> position in the data source to the area pointed at by <b>ptr</b>. This function may read less bytes than requested.</p>
<p>This function returns as quickly as possible; it does not wait for the read to complete. On a successful return, this work will continue in the background. If the work begins, even failure is asynchronous: a failing return value from this function only means the work couldn't start at all.</p>
<p><b>ptr</b> must remain available until the work is done, and may be accessed by the system at any time until then. Do not allocate it on the stack, as this might take longer than the life of the calling function to complete!</p>
<p>An <b>SDL_AsyncIOQueue</b> must be specified. The newly-created task will be added to it when it completes its work.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>asyncio</i></dt> 
<dd>a pointer to an <b>SDL_AsyncIO</b> structure.</dd> 
<dt><i>ptr</i></dt> 
<dd>a pointer to a buffer to read data into.</dd> 
<dt><i>offset</i></dt> 
<dd>the position to start reading in the data source.</dd> 
<dt><i>size</i></dt> 
<dd>the number of bytes to read from the data source.</dd> 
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
<p><b>SDL_WriteAsyncIO</b>(3), <b>SDL_CreateAsyncIOQueue</b>(3)</p>
