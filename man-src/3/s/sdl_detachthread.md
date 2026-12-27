---
title: "SDL_DetachThread(3)"
name: "sdl_detachthread"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_detachthread/"
description: "SDL_DetachThread – Let a thread clean up on exit without intervention."
---

<p>SDL_DetachThread – Let a thread clean up on exit without intervention.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
void SDL_DetachThread(SDL_Thread *thread);</code></pre><h2>DESCRIPTION</h2>
<p>A thread may be &quot;detached&quot; to signify that it should not remain until another thread has called <b>SDL_WaitThread</b>() on it. Detaching a thread is useful for long-running threads that nothing needs to synchronize with or further manage. When a detached thread is done, it simply goes away.</p>
<p>There is no way to recover the return code of a detached thread. If you need this, don't detach the thread and instead use <b>SDL_WaitThread</b>().</p>
<p>Once a thread is detached, you should usually assume the <b>SDL_Thread</b> isn't safe to reference again, as it will become invalid immediately upon the detached thread's exit, instead of remaining until someone has called <b>SDL_WaitThread</b>() to finally clean it up. As such, don't detach the same thread more than once.</p>
<p>If a thread has already exited when passed to <b>SDL_DetachThread</b>(), it will stop waiting for a call to <b>SDL_WaitThread</b>() and clean up immediately. It is not safe to detach a thread that might be used with <b>SDL_WaitThread</b>().</p>
<p>You may not call <b>SDL_WaitThread</b>() on a thread that has been detached. Use either that function or this one, but not both, or behavior is undefined.</p>
<p>It is safe to pass NULL to this function; it is a no-op.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>thread</i></dt> 
<dd>the <b>SDL_Thread</b> pointer that was returned from the <b>SDL_CreateThread</b>() call that started this thread.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_createthread/">SDL_CreateThread</a></b>(3), <b><a href="/docs/linux/man/3-sdl_waitthread/">SDL_WaitThread</a></b>(3)</p>
