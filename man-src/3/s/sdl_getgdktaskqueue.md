---
title: "SDL_GetGDKTaskQueue(3)"
name: "sdl_getgdktaskqueue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgdktaskqueue/"
description: "SDL_GetGDKTaskQueue – Gets a reference to the global async task queue handle for GDK, initializing if needed."
---

<p>SDL_GetGDKTaskQueue – Gets a reference to the global async task queue handle for GDK, initializing if needed.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
bool SDL_GetGDKTaskQueue(XTaskQueueHandle *outTaskQueue);</code></pre><h2>DESCRIPTION</h2>
<p>Once you are done with the task queue, you should call XTaskQueueCloseHandle to reduce the reference count to avoid a resource leak.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>outTaskQueue</i></dt> 
<dd>a pointer to be filled in with task queue handle.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
