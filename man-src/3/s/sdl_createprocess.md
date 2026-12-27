---
title: "SDL_CreateProcess(3)"
name: "sdl_createprocess"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createprocess/"
description: "SDL_CreateProcess – Create a new process."
---

<p>SDL_CreateProcess – Create a new process.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_process.h&gt;
SDL_Process * SDL_CreateProcess(const char * const *args, bool pipe_stdio);</code></pre><h2>DESCRIPTION</h2>
<p>The path to the executable is supplied in args[0]. args[1..N] are additional arguments passed on the command line of the new process, and the argument list should be terminated with a NULL, e.g.:</p>

<dl> 
 
<dd> <pre>const char *args[] = { &quot;myprogram&quot;, &quot;argument&quot;, NULL };
    </pre> </dd>
</dl>
<p>Setting pipe_stdio to true is equivalent to setting <b>SDL_PROP_PROCESS_CREATE_STDIN_NUMBER</b> and <b>SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER</b> to <b>SDL_PROCESS_STDIO_APP</b>, and will allow the use of <b>SDL_ReadProcess</b>() or <b>SDL_GetProcessInput</b>() and <b>SDL_GetProcessOutput</b>().</p>
<p>See <b>SDL_CreateProcessWithProperties</b>() for more details.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>args</i></dt> 
<dd>the path and arguments for the new process.</dd> 
<dt><i>pipe_stdio</i></dt> 
<dd>true to create pipes to the process's standard input and from the process's standard output, false for the process to have no input and inherit the application's standard output.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the newly created and running process, or NULL if the process couldn't be created.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProcessWithProperties</b>(3), <b>SDL_GetProcessProperties</b>(3), <b>SDL_ReadProcess</b>(3), <b>SDL_GetProcessInput</b>(3), <b>SDL_GetProcessOutput</b>(3), <b>SDL_KillProcess</b>(3), <b>SDL_WaitProcess</b>(3), <b>SDL_DestroyProcess</b>(3)</p>
