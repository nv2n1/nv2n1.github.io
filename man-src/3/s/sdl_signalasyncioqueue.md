---
title: "SDL_SignalAsyncIOQueue(3)"
name: "sdl_signalasyncioqueue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_signalasyncioqueue/"
description: "SDL_SignalAsyncIOQueue – Wake up any threads that are blocking in SDL_WaitAsyncIOResult()."
---

<p>SDL_SignalAsyncIOQueue – Wake up any threads that are blocking in <b>SDL_WaitAsyncIOResult</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
void SDL_SignalAsyncIOQueue(SDL_AsyncIOQueue *queue);</code></pre><h2>DESCRIPTION</h2>
<p>This will unblock any threads that are sleeping in a call to <b>SDL_WaitAsyncIOResult</b> for the specified queue, and cause them to return from that function.</p>
<p>This can be useful when destroying a queue to make sure nothing is touching it indefinitely. In this case, once this call completes, the caller should take measures to make sure any previously-blocked threads have returned from their wait and will not touch the queue again (perhaps by setting a flag to tell the threads to terminate and then using <b>SDL_WaitThread</b>() to make sure they've done so).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>queue</i></dt> 
<dd>the async I/O task queue to signal.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_WaitAsyncIOResult</b>(3)</p>
