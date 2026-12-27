---
title: "SDL_WaitProcess(3)"
name: "sdl_waitprocess"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_waitprocess/"
description: "SDL_WaitProcess – Wait for a process to finish."
---

<p>SDL_WaitProcess – Wait for a process to finish.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_process.h&gt;
bool SDL_WaitProcess(SDL_Process *process, bool block, int *exitcode);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called multiple times to get the status of a process.</p>
<p>The exit code will be the exit code of the process if it terminates normally, a negative signal if it terminated due to a signal, or -255 otherwise. It will not be changed if the process is still running.</p>
<p>If you create a process with standard output piped to the application <b></b>(<b>pipe_stdio</b> being true) then you should read all of the process output before calling <b>SDL_WaitProcess</b>(). If you don't do this the process might be blocked indefinitely waiting for output to be read and <b>SDL_WaitProcess</b>() will never return true;</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>process</i></dt> 
<dd>The process to wait for.</dd> 
<dt><i>block</i></dt> 
<dd>If true, block until the process finishes; otherwise, report on the process' status.</dd> 
<dt><i>exitcode</i></dt> 
<dd>a pointer filled in with the process exit code if the process has exited, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the process exited, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProcess</b>(3), <b>SDL_CreateProcessWithProperties</b>(3), <b>SDL_KillProcess</b>(3), <b>SDL_DestroyProcess</b>(3)</p>
