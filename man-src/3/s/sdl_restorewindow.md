---
title: "SDL_RestoreWindow(3)"
name: "sdl_restorewindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_restorewindow/"
description: "SDL_RestoreWindow – Request that the size and position of a minimized or maximized window be restored."
---

<p>SDL_RestoreWindow – Request that the size and position of a minimized or maximized window be restored.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_RestoreWindow(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>If the window is in a fullscreen state, this request has no direct effect. It may alter the state the window is returned to when leaving fullscreen.</p>
<p>On some windowing systems this request is asynchronous and the new window state may not have have been applied immediately upon the return of this function. If an immediate change is required, call <b>SDL_SyncWindow</b>() to block until the changes have taken effect.</p>
<p>When the window state changes, an <b>SDL_EVENT_WINDOW_RESTORED</b> event will be emitted. Note that, as this is just a request, the windowing system can deny the state change.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to restore.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_MaximizeWindow</b>(3), <b>SDL_MinimizeWindow</b>(3), <b>SDL_SyncWindow</b>(3)</p>
