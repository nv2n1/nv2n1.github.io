---
title: "SDL_WaitAsyncIOResult(3)"
name: "sdl_waitasyncioresult"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_waitasyncioresult/"
description: "SDL_WaitAsyncIOResult – Block until an async I/O task queue has a completed task."
---

<p>SDL_WaitAsyncIOResult – Block until an async I/O task queue has a completed task.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
bool SDL_WaitAsyncIOResult(SDL_AsyncIOQueue *queue, SDL_AsyncIOOutcome *outcome, Sint32 timeoutMS);</code></pre><h2>DESCRIPTION</h2>
<p>This function puts the calling thread to sleep until there a task assigned to the queue that has finished.</p>
<p>If a task assigned to the queue has finished, this will return true and fill in <b>outcome</b> with the details of the task. If no task in the queue has finished, this function will return false.</p>
<p>If a task has completed, this function will free its resources and the task pointer will no longer be valid. The task will be removed from the queue.</p>
<p>It is safe for multiple threads to call this function on the same queue at once; a completed task will only go to one of the threads.</p>
<p>Note that by the nature of various platforms, more than one waiting thread may wake to handle a single task, but only one will obtain it, so <b>timeoutMS</b> is a _maximum_ wait time, and this function may return false sooner.</p>
<p>This function may return false if there was a system error, the OS inadvertently awoke multiple threads, or if <b>SDL_SignalAsyncIOQueue</b>() was called to wake up all waiting threads without a finished task.</p>
<p>A timeout can be used to specify a maximum wait time, but rather than polling, it is possible to have a timeout of -1 to wait forever, and use <b>SDL_SignalAsyncIOQueue</b>() to wake up the waiting threads later.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>queue</i></dt> 
<dd>the async I/O task queue to wait on.</dd> 
<dt><i>outcome</i></dt> 
<dd>details of a finished task will be written here. May not be NULL.</dd> 
<dt><i>timeoutMS</i></dt> 
<dd>the maximum time to wait, in milliseconds, or -1 to wait indefinitely.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if task has completed, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SignalAsyncIOQueue</b>(3)</p>
