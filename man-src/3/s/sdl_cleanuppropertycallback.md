---
title: "SDL_CleanupPropertyCallback(3)"
name: "sdl_cleanuppropertycallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_cleanuppropertycallback/"
description: "SDL_CleanupPropertyCallback – A callback used to free resources when a property is deleted."
---

<p>SDL_CleanupPropertyCallback – A callback used to free resources when a property is deleted.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
typedef void (SDLCALL *SDL_CleanupPropertyCallback)(void *userdata, void *value);</code></pre><h2>DESCRIPTION</h2>
<p>This should release any resources associated with <b>value</b> that are no longer needed.</p>
<p>This callback is set per-property. Different properties in the same group can have different cleanup callbacks.</p>
<p>This callback will be called _during_ <b>SDL_SetPointerPropertyWithCleanup</b> if the function fails for any reason.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an app-defined pointer passed to the callback.</dd> 
<dt><i>value</i></dt> 
<dd>the pointer assigned to the property to clean up.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This callback may fire without any locks held; if this is a concern, the app should provide its own locking.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetPointerPropertyWithCleanup</b>(3)</p>
