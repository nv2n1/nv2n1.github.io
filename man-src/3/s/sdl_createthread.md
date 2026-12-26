---
title: "sdl_createthread(3)"
name: "sdl_createthread"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createthread/"
description: "SDL_CreateThread – Create a new thread with a default stack size."
---

<p>SDL_CreateThread – Create a new thread with a default stack size.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
SDL_Thread * SDL_CreateThread(SDL_ThreadFunction fn, const char *name, void *data);</code></pre><h2>DESCRIPTION</h2>
<p>This is a convenience function, equivalent to calling <b>SDL_CreateThreadWithProperties</b> with the following properties set:</p>
<p>• <b>SDL_PROP_THREAD_CREATE_ENTRY_FUNCTION_POINTER</b>: <b>fn</b></p>
<p>• <b>SDL_PROP_THREAD_CREATE_NAME_STRING</b>: <b>name</b></p>
<p>• <b>SDL_PROP_THREAD_CREATE_USERDATA_POINTER</b>: <b>data</b></p>
<p>Note that this &quot;function&quot; is actually a macro that calls an internal function with two extra parameters not listed here; they are hidden through preprocessor macros and are needed to support various C runtimes at the point of the function call. Language bindings that aren't using the C headers will need to deal with this.</p>
<p>Usually, apps should just call this function the same way on every platform and let the macros hide the details.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>fn</i></dt> 
<dd>the <b>SDL_ThreadFunction</b> function to call in the new thread.</dd> 
<dt><i>name</i></dt> 
<dd>the name of the thread.</dd> 
<dt><i>data</i></dt> 
<dd>a pointer that is passed to <b>fn</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an opaque pointer to the new thread object on success, NULL if the new thread could not be created; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateThreadWithProperties</b>(3), <b><a href="/docs/linux/man/3-sdl_waitthread/">SDL_WaitThread</a></b>(3)</p>
