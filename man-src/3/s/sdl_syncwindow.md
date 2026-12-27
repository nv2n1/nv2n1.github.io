---
title: "SDL_SyncWindow(3)"
name: "sdl_syncwindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_syncwindow/"
description: "SDL_SyncWindow – Block until any pending window state is finalized."
---

<p>SDL_SyncWindow – Block until any pending window state is finalized.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SyncWindow(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>On asynchronous windowing systems, this acts as a synchronization barrier for pending window state. It will attempt to wait until any pending window state has been applied and is guaranteed to return within finite time. Note that for how long it can potentially block depends on the underlying window system, as window state changes may involve somewhat lengthy animations that must complete before the window is in its final requested state.</p>
<p>On windowing systems where changes are immediate, this does nothing.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window for which to wait for the pending state to be applied.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false if the operation timed out before the window was in the requested state.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowSize</b>(3), <b>SDL_SetWindowPosition</b>(3), <b>SDL_SetWindowFullscreen</b>(3), <b>SDL_MinimizeWindow</b>(3), <b>SDL_MaximizeWindow</b>(3), <b>SDL_RestoreWindow</b>(3), <b>SDL_HINT_VIDEO_SYNC_WINDOW_OPERATIONS</b>(3)</p>
