---
title: "SDL_GetAsyncIOResult(3)"
name: "sdl_getasyncioresult"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getasyncioresult/"
description: "SDL_GetAsyncIOResult – Query an async I/O task queue for completed tasks."
---

<p>SDL_GetAsyncIOResult – Query an async I/O task queue for completed tasks.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
bool SDL_GetAsyncIOResult(SDL_AsyncIOQueue *queue, SDL_AsyncIOOutcome *outcome);</code></pre><h2>DESCRIPTION</h2>
<p>If a task assigned to this queue has finished, this will return true and fill in <b>outcome</b> with the details of the task. If no task in the queue has finished, this function will return false. This function does not block.</p>
<p>If a task has completed, this function will free its resources and the task pointer will no longer be valid. The task will be removed from the queue.</p>
<p>It is safe for multiple threads to call this function on the same queue at once; a completed task will only go to one of the threads.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>queue</i></dt> 
<dd>the async I/O task queue to query.</dd> 
<dt><i>outcome</i></dt> 
<dd>details of a finished task will be written here. May not be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if a task has completed, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_WaitAsyncIOResult</b>(3)</p>
