---
title: "SDL_RunOnMainThread(3)"
name: "sdl_runonmainthread"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_runonmainthread/"
description: "SDL_RunOnMainThread – Call a function on the main thread during event processing."
---

<p>SDL_RunOnMainThread – Call a function on the main thread during event processing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
bool SDL_RunOnMainThread(SDL_MainThreadCallback callback, void *userdata, bool wait_complete);</code></pre><h2>DESCRIPTION</h2>
<p>If this is called on the main thread, the callback is executed immediately. If this is called on another thread, this callback is queued for execution on the main thread during event processing.</p>
<p>Be careful of deadlocks when using this functionality. You should not have the main thread wait for the current thread while this function is being called with <b>wait_complete</b> true.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>callback</i></dt> 
<dd>the callback to call on the main thread.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer that is passed to <b>callback</b>.  </dd> 
<dt><i>wait_complete</i></dt> 
<dd>true to wait for the callback to complete, false to return immediately.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_IsMainThread</b>(3)</p>
