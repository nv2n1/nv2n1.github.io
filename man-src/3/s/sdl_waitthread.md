---
title: "sdl_waitthread(3)"
name: "sdl_waitthread"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_waitthread/"
description: "SDL_WaitThread – Wait for a thread to finish."
---

<p>SDL_WaitThread – Wait for a thread to finish.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
void SDL_WaitThread(SDL_Thread *thread, int *status);</code></pre><h2>DESCRIPTION</h2>
<p>Threads that haven't been detached will remain until this function cleans them up. Not doing so is a resource leak.</p>
<p>Once a thread has been cleaned up through this function, the <b>SDL_Thread</b> that references it becomes invalid and should not be referenced again. As such, only one thread may call <b>SDL_WaitThread</b>() on another.</p>
<p>The return code from the thread function is placed in the area pointed to by <b>status</b>, if <b>status</b> is not NULL.</p>
<p>You may not wait on a thread that has been used in a call to <b>SDL_DetachThread</b>(). Use either that function or this one, but not both, or behavior is undefined.</p>
<p>It is safe to pass a NULL thread to this function; it is a no-op.</p>
<p>Note that the thread pointer is freed by this function and is not valid afterward.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>thread</i></dt> 
<dd>the <b>SDL_Thread</b> pointer that was returned from the <b>SDL_CreateThread</b>() call that started this thread.</dd> 
<dt><i>status</i></dt> 
<dd>a pointer filled in with the value returned from the thread function by its 'return', or -1 if the thread has been detached or isn't valid, may be NULL.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, but only a single thread can wait any specific thread to finish.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_createthread/">SDL_CreateThread</a></b>(3), <b>SDL_DetachThread</b>(3)</p>
