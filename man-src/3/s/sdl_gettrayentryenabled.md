---
title: "SDL_GetTrayEntryEnabled(3)"
name: "sdl_gettrayentryenabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettrayentryenabled/"
description: "SDL_GetTrayEntryEnabled – Gets whether or not an entry is enabled."
---

<p>SDL_GetTrayEntryEnabled – Gets whether or not an entry is enabled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
bool SDL_GetTrayEntryEnabled(SDL_TrayEntry *entry);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>entry</i></dt> 
<dd>the entry to be read.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the entry is enabled; false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTrayEntries</b>(3), <b>SDL_InsertTrayEntryAt</b>(3), <b>SDL_SetTrayEntryEnabled</b>(3)</p>
