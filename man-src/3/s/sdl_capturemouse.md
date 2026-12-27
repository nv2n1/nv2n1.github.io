---
title: "SDL_CaptureMouse(3)"
name: "sdl_capturemouse"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_capturemouse/"
description: "SDL_CaptureMouse – Capture the mouse and to track input outside an SDL window."
---

<p>SDL_CaptureMouse – Capture the mouse and to track input outside an SDL window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
bool SDL_CaptureMouse(bool enabled);</code></pre><h2>DESCRIPTION</h2>
<p>Capturing enables your app to obtain mouse events globally, instead of just within your window. Not all video targets support this function. When capturing is enabled, the current window will get all mouse events, but unlike relative mode, no change is made to the cursor and it is not restrained to your window.</p>
<p>This function may also deny mouse input to other windows--both those in your application and others on the system--so you should use this function sparingly, and in small bursts. For example, you might want to track the mouse while the user is dragging something, until the user releases a mouse button. It is not recommended that you capture the mouse for long periods of time, such as the entire time your app is running. For that, you should probably use <b>SDL_SetWindowRelativeMouseMode</b>() or <b>SDL_SetWindowMouseGrab</b>(), depending on your goals.</p>
<p>While captured, mouse events still report coordinates relative to the current (foreground) window, but those coordinates may be outside the bounds of the window (including negative values). Capturing is only allowed for the foreground window. If the window loses focus while capturing, the capture will be disabled automatically.</p>
<p>While capturing is enabled, the current window will have the <b>SDL_WINDOW_MOUSE_CAPTURE</b> flag set.</p>
<p>Please note that SDL will attempt to &quot;auto capture&quot; the mouse while the user is pressing a button; this is to try and make mouse behavior more consistent between platforms, and deal with the common case of a user dragging the mouse outside of the window. This means that if you are calling <b>SDL_CaptureMouse</b>() only to deal with this situation, you do not have to (although it is safe to do so). If this causes problems for your app, you can disable auto capture by setting the <b>SDL_HINT_MOUSE_AUTO_CAPTURE</b> hint to zero.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>enabled</i></dt> 
<dd>true to enable capturing, false to disable.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGlobalMouseState</b>(3)</p>
