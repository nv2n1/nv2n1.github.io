---
title: "SDL_SetTrayEntryCallback(3)"
name: "sdl_settrayentrycallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settrayentrycallback/"
description: "SDL_SetTrayEntryCallback – Sets a callback to be invoked when the entry is selected."
---

<p>SDL_SetTrayEntryCallback – Sets a callback to be invoked when the entry is selected.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
void SDL_SetTrayEntryCallback(SDL_TrayEntry *entry, SDL_TrayCallback callback, void *userdata);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>entry</i></dt> 
<dd>the entry to be updated.</dd> 
<dt><i>callback</i></dt> 
<dd>a callback to be invoked when the entry is selected.</dd> 
<dt><i>userdata</i></dt> 
<dd>an optional pointer to pass extra data to the callback when it will be invoked.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTrayEntries</b>(3), <b>SDL_InsertTrayEntryAt</b>(3)</p>
