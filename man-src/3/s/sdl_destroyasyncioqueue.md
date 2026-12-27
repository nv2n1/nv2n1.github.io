---
title: "SDL_DestroyAsyncIOQueue(3)"
name: "sdl_destroyasyncioqueue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroyasyncioqueue/"
description: "SDL_DestroyAsyncIOQueue – Destroy a previously-created async I/O task queue."
---

<p>SDL_DestroyAsyncIOQueue – Destroy a previously-created async I/O task queue.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
void SDL_DestroyAsyncIOQueue(SDL_AsyncIOQueue *queue);</code></pre><h2>DESCRIPTION</h2>
<p>If there are still tasks pending for this queue, this call will block until those tasks are finished. All those tasks will be deallocated. Their results will be lost to the app.</p>
<p>Any pending reads from <b>SDL_LoadFileAsync</b>() that are still in this queue will have their buffers deallocated by this function, to prevent a memory leak.</p>
<p>Once this function is called, the queue is no longer valid and should not be used, including by other threads that might access it while destruction is blocking on pending tasks.</p>
<p>Do not destroy a queue that still has threads waiting on it through <b>SDL_WaitAsyncIOResult</b>(). You can call <b>SDL_SignalAsyncIOQueue</b>() first to unblock those threads, and take measures (such as <b>SDL_WaitThread</b>()) to make sure they have finished their wait and won't wait on the queue again.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>queue</i></dt> 
<dd>the task queue to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, so long as no other thread is waiting on the queue with <b>SDL_WaitAsyncIOResult</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
