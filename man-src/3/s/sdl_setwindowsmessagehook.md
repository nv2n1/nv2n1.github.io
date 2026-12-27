---
title: "SDL_SetWindowsMessageHook(3)"
name: "sdl_setwindowsmessagehook"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowsmessagehook/"
description: "SDL_SetWindowsMessageHook – Set a callback for every Windows message, run before TranslateMessage()."
---

<p>SDL_SetWindowsMessageHook – Set a callback for every Windows message, run before TranslateMessage().</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
void SDL_SetWindowsMessageHook(SDL_WindowsMessageHook callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>The callback may modify the message, and should return true if the message should continue to be processed, or false to prevent further processing.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>callback</i></dt> 
<dd>the <b>SDL_WindowsMessageHook</b> function to call.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer to pass to every iteration of <b>callback</b>.  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_WindowsMessageHook</b>(3type), <b>SDL_HINT_WINDOWS_ENABLE_MESSAGELOOP</b>(3)</p>
