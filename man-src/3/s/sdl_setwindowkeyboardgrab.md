---
title: "SDL_SetWindowKeyboardGrab(3)"
name: "sdl_setwindowkeyboardgrab"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowkeyboardgrab/"
description: "SDL_SetWindowKeyboardGrab – Set a window's keyboard grab mode."
---

<p>SDL_SetWindowKeyboardGrab – Set a window's keyboard grab mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowKeyboardGrab(SDL_Window *window, bool grabbed);</code></pre><h2>DESCRIPTION</h2>
<p>Keyboard grab enables capture of system keyboard shortcuts like Alt+Tab or the Meta/Super key. Note that not all system keyboard shortcuts can be captured by applications (one example is Ctrl+Alt+Del on Windows).</p>
<p>This is primarily intended for specialized applications such as VNC clients or VM frontends. Normal games should not use keyboard grab.</p>
<p>When keyboard grab is enabled, SDL will continue to handle Alt+Tab when the window is full-screen to ensure the user is not trapped in your application. If you have a custom keyboard shortcut to exit fullscreen mode, you may suppress this behavior with <b>SDL_HINT_ALLOW_ALT_TAB_WHILE_GRABBED</b>.</p>
<p>If the caller enables a grab while another window is currently grabbed, the other window loses its grab in favor of the caller's window.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window for which the keyboard grab mode should be set.</dd> 
<dt><i>grabbed</i></dt> 
<dd>this is true to grab keyboard, and false to release.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowKeyboardGrab</b>(3), <b>SDL_SetWindowMouseGrab</b>(3)</p>
