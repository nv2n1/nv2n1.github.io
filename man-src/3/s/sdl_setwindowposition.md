---
title: "SDL_SetWindowPosition(3)"
name: "sdl_setwindowposition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowposition/"
description: "SDL_SetWindowPosition – Request that the window's position be set."
---

<p>SDL_SetWindowPosition – Request that the window's position be set.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowPosition(SDL_Window *window, int x, int y);</code></pre><h2>DESCRIPTION</h2>
<p>If the window is in an exclusive fullscreen or maximized state, this request has no effect.</p>
<p>This can be used to reposition fullscreen-desktop windows onto a different display, however, as exclusive fullscreen windows are locked to a specific display, they can only be repositioned programmatically via <b>SDL_SetWindowFullscreenMode</b>().</p>
<p>On some windowing systems this request is asynchronous and the new coordinates may not have have been applied immediately upon the return of this function. If an immediate change is required, call <b>SDL_SyncWindow</b>() to block until the changes have taken effect.</p>
<p>When the window position changes, an <b>SDL_EVENT_WINDOW_MOVED</b> event will be emitted with the window's new coordinates. Note that the new coordinates may not match the exact coordinates requested, as some windowing systems can restrict the position of the window in certain scenarios (e.g. constraining the position so the window is always within desktop bounds). Additionally, as this is just a request, it can be denied by the windowing system.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to reposition.</dd> 
<dt><i>x</i></dt> 
<dd>the x coordinate of the window, or <b>SDL_WINDOWPOS_CENTERED</b> or <b>SDL_WINDOWPOS_UNDEFINED</b>.  </dd> 
<dt><i>y</i></dt> 
<dd>the y coordinate of the window, or <b>SDL_WINDOWPOS_CENTERED</b> or <b>SDL_WINDOWPOS_UNDEFINED</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowPosition</b>(3), <b>SDL_SyncWindow</b>(3)</p>
