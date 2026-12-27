---
title: "SDL_SetTrayEntryEnabled(3)"
name: "sdl_settrayentryenabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settrayentryenabled/"
description: "SDL_SetTrayEntryEnabled – Sets whether or not an entry is enabled."
---

<p>SDL_SetTrayEntryEnabled – Sets whether or not an entry is enabled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
void SDL_SetTrayEntryEnabled(SDL_TrayEntry *entry, bool enabled);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>entry</i></dt> 
<dd>the entry to be updated.</dd> 
<dt><i>enabled</i></dt> 
<dd>true if the entry should be enabled; false otherwise.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTrayEntries</b>(3), <b>SDL_InsertTrayEntryAt</b>(3), <b>SDL_GetTrayEntryEnabled</b>(3)</p>
