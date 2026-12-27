---
title: "SDL_GetProcessProperties(3)"
name: "sdl_getprocessproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getprocessproperties/"
description: "SDL_GetProcessProperties – Get the properties associated with a process."
---

<p>SDL_GetProcessProperties – Get the properties associated with a process.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_process.h&gt;
SDL_PropertiesID SDL_GetProcessProperties(SDL_Process *process);</code></pre><h2>DESCRIPTION</h2>
<p>The following read-only properties are provided by SDL:</p>
<p>• <b>SDL_PROP_PROCESS_PID_NUMBER</b>: the process ID of the process.</p>
<p>• <b>SDL_PROP_PROCESS_STDIN_POINTER</b>: an <b>SDL_IOStream</b> that can be used to write input to the process, if it was created with <b>SDL_PROP_PROCESS_CREATE_STDIN_NUMBER</b> set to <b>SDL_PROCESS_STDIO_APP</b>.</p>
<p>• <b>SDL_PROP_PROCESS_STDOUT_POINTER</b>: a non-blocking <b>SDL_IOStream</b> that can be used to read output from the process, if it was created with <b>SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER</b> set to <b>SDL_PROCESS_STDIO_APP</b>.</p>
<p>• <b>SDL_PROP_PROCESS_STDERR_POINTER</b>: a non-blocking <b>SDL_IOStream</b> that can be used to read error output from the process, if it was created with <b>SDL_PROP_PROCESS_CREATE_STDERR_NUMBER</b> set to <b>SDL_PROCESS_STDIO_APP</b>.</p>
<p>• <b>SDL_PROP_PROCESS_BACKGROUND_BOOLEAN</b>: true if the process is running in the background.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>process</i></dt> 
<dd>the process to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProcess</b>(3), <b>SDL_CreateProcessWithProperties</b>(3)</p>
