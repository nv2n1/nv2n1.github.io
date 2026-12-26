---
title: "sdl_geterror(3)"
name: "sdl_geterror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_geterror/"
description: "SDL_GetError – Retrieve a message about the last error that occurred on the current thread."
---

<p>SDL_GetError – Retrieve a message about the last error that occurred on the current thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_error.h&gt;
const char * SDL_GetError(void);</code></pre><h2>DESCRIPTION</h2>
<p>It is possible for multiple errors to occur before calling <b>SDL_GetError</b>(). Only the last error is returned.</p>
<p>The message is only applicable when an SDL function has signaled an error. You must check the return values of SDL function calls to determine when to appropriately call <b>SDL_GetError</b>(). You should <i>not</i> use the results of <b>SDL_GetError</b>() to decide if an error has occurred! Sometimes SDL will set an error string even when reporting success.</p>
<p>SDL will <i>not</i> clear the error string for successful API calls. You <i>must</i> check return values for failure cases before you can assume the error string applies.</p>
<p>Error strings are set per-thread, so an error set in a different thread will not interfere with the current thread's operation.</p>
<p>The returned value is a thread-local string which will remain valid until the current thread's error string is changed. The caller should make a copy if the value is needed after the next SDL API call.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a message with information about the specific error that occurred, or an empty string if there hasn't been an error message set since the last call to <b>SDL_ClearError</b>().</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ClearError</b>(3), <b>SDL_SetError</b>(3)</p>
