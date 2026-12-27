---
title: "SDL_DestroyProcess(3)"
name: "sdl_destroyprocess"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroyprocess/"
description: "SDL_DestroyProcess – Destroy a previously created process object."
---

<p>SDL_DestroyProcess – Destroy a previously created process object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_process.h&gt;
void SDL_DestroyProcess(SDL_Process *process);</code></pre><h2>DESCRIPTION</h2>
<p>Note that this does not stop the process, just destroys the SDL object used to track it. If you want to stop the process you should use <b>SDL_KillProcess</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>process</i></dt> 
<dd>The process object to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProcess</b>(3), <b>SDL_CreateProcessWithProperties</b>(3), <b>SDL_KillProcess</b>(3)</p>
