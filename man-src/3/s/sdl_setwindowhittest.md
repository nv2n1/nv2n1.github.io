---
title: "SDL_SetWindowHitTest(3)"
name: "sdl_setwindowhittest"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowhittest/"
description: "SDL_SetWindowHitTest – Provide a callback that decides if a window region has special properties."
---

<p>SDL_SetWindowHitTest – Provide a callback that decides if a window region has special properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowHitTest(SDL_Window *window, SDL_HitTest callback, void *callback_data);</code></pre><h2>DESCRIPTION</h2>
<p>Normally windows are dragged and resized by decorations provided by the system window manager (a title bar, borders, etc), but for some apps, it makes sense to drag them from somewhere else inside the window itself; for example, one might have a borderless window that wants to be draggable from any part, or simulate its own title bar, etc.</p>
<p>This function lets the app provide a callback that designates pieces of a given window as special. This callback is run during event processing if we need to tell the OS to treat a region of the window specially; the use of this callback is known as &quot;hit testing.&quot;</p>
<p>Mouse input may not be delivered to your application if it is within a special area; the OS will often apply that input to moving the window or resizing the window and not deliver it to the application.</p>
<p>Specifying NULL for a callback disables hit-testing. Hit-testing is disabled by default.</p>
<p>Platforms that don't support this functionality will return false unconditionally, even if you're attempting to disable hit-testing.</p>
<p>Your callback may fire at any time, and its firing does not indicate any specific behavior (for example, on Windows, this certainly might fire when the OS is deciding whether to drag your window, but it fires for lots of other reasons, too, some unrelated to anything you probably care about _and when the mouse isn't actually at the location it is testing_). Since this can fire at any time, you should try to keep your callback efficient, devoid of allocations, etc.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to set hit-testing on.</dd> 
<dt><i>callback</i></dt> 
<dd>the function to call when doing a hit-test.</dd> 
<dt><i>callback_data</i></dt> 
<dd>an app-defined void pointer passed to <b>callback</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
