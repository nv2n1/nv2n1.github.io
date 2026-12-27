---
title: "SDL_GetProcessOutput(3)"
name: "sdl_getprocessoutput"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getprocessoutput/"
description: "SDL_GetProcessOutput – Get the SDL_IOStream associated with process standard output."
---

<p>SDL_GetProcessOutput – Get the <b>SDL_IOStream</b> associated with process standard output.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_process.h&gt;
SDL_IOStream * SDL_GetProcessOutput(SDL_Process *process);</code></pre><h2>DESCRIPTION</h2>
<p>The process must have been created with <b>SDL_CreateProcess</b>() and pipe_stdio set to true, or with <b>SDL_CreateProcessWithProperties</b>() and <b>SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER</b> set to <b>SDL_PROCESS_STDIO_APP</b>.</p>
<p>Reading from this stream can return 0 with <b>SDL_GetIOStatus</b>() returning <b>SDL_IO_STATUS_NOT_READY</b> if no output is available yet.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>process</i></dt> 
<dd>The process to get the output stream for.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the output stream or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProcess</b>(3), <b>SDL_CreateProcessWithProperties</b>(3), <b>SDL_GetProcessInput</b>(3)</p>
