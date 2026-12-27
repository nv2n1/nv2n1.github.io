---
title: "SDL_MaximizeWindow(3)"
name: "sdl_maximizewindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_maximizewindow/"
description: "SDL_MaximizeWindow – Request that the window be made as large as possible."
---

<p>SDL_MaximizeWindow – Request that the window be made as large as possible.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_MaximizeWindow(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>Non-resizable windows can't be maximized. The window must have the <b>SDL_WINDOW_RESIZABLE</b> flag set, or this will have no effect.</p>
<p>On some windowing systems this request is asynchronous and the new window state may not have have been applied immediately upon the return of this function. If an immediate change is required, call <b>SDL_SyncWindow</b>() to block until the changes have taken effect.</p>
<p>When the window state changes, an <b>SDL_EVENT_WINDOW_MAXIMIZED</b> event will be emitted. Note that, as this is just a request, the windowing system can deny the state change.</p>
<p>When maximizing a window, whether the constraints set via <b>SDL_SetWindowMaximumSize</b>() are honored depends on the policy of the window manager. Win32 and macOS enforce the constraints when maximizing, while X11 and Wayland window managers may vary.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to maximize.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_MinimizeWindow</b>(3), <b>SDL_RestoreWindow</b>(3), <b>SDL_SyncWindow</b>(3)</p>
