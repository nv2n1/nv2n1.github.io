---
title: "SDL_TrayCallback(3)"
name: "sdl_traycallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_traycallback/"
description: "SDL_TrayCallback – A callback that is invoked when a tray entry is selected."
---

<p>SDL_TrayCallback – A callback that is invoked when a tray entry is selected.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
typedef void (SDLCALL *SDL_TrayCallback)(void *userdata, SDL_TrayEntry *entry);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an optional pointer to pass extra data to the callback when it will be invoked.</dd> 
<dt><i>entry</i></dt> 
<dd>the tray entry that was selected.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetTrayEntryCallback</b>(3)</p>
