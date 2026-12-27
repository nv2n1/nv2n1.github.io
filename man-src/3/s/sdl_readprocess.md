---
title: "SDL_ReadProcess(3)"
name: "sdl_readprocess"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_readprocess/"
description: "SDL_ReadProcess – Read all the output from a process."
---

<p>SDL_ReadProcess – Read all the output from a process.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_process.h&gt;
void * SDL_ReadProcess(SDL_Process *process, size_t *datasize, int *exitcode);</code></pre><h2>DESCRIPTION</h2>
<p>If a process was created with I/O enabled, you can use this function to read the output. This function blocks until the process is complete, capturing all output, and providing the process exit code.</p>
<p>The data is allocated with a zero byte at the end (null terminated) for convenience. This extra byte is not included in the value reported via <b>datasize</b>.</p>
<p>The data should be freed with <b>SDL_free</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>process</i></dt> 
<dd>The process to read.</dd> 
<dt><i>datasize</i></dt> 
<dd>a pointer filled in with the number of bytes read, may be NULL.</dd> 
<dt><i>exitcode</i></dt> 
<dd>a pointer filled in with the process exit code if the process has exited, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the data or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProcess</b>(3), <b>SDL_CreateProcessWithProperties</b>(3), <b>SDL_DestroyProcess</b>(3)</p>
