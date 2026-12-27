---
title: "SDL_WindowsMessageHook(3)"
name: "sdl_windowsmessagehook"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_windowsmessagehook/"
description: "SDL_WindowsMessageHook – A callback to be used with SDL_SetWindowsMessageHook."
---

<p>SDL_WindowsMessageHook – A callback to be used with <b>SDL_SetWindowsMessageHook</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
typedef bool (SDLCALL *SDL_WindowsMessageHook)(void *userdata, MSG *msg);</code></pre><h2>DESCRIPTION</h2>
<p>This callback may modify the message, and should return true if the message should continue to be processed, or false to prevent further processing.</p>
<p>As this is processing a message directly from the Windows event loop, this callback should do the minimum required work and return quickly.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>the app-defined pointer provided to <b>SDL_SetWindowsMessageHook</b>.  </dd> 
<dt><i>msg</i></dt> 
<dd>a pointer to a Win32 event structure to process.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true to let event continue on, false to drop it.</p>
 <h2>THREAD SAFETY</h2>
<p>This may only be called (by SDL) from the thread handling the Windows event loop.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowsMessageHook</b>(3), <b>SDL_HINT_WINDOWS_ENABLE_MESSAGELOOP</b>(3)</p>
