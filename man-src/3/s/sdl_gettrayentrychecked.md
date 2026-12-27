---
title: "SDL_GetTrayEntryChecked(3)"
name: "sdl_gettrayentrychecked"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettrayentrychecked/"
description: "SDL_GetTrayEntryChecked – Gets whether or not an entry is checked."
---

<p>SDL_GetTrayEntryChecked – Gets whether or not an entry is checked.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
bool SDL_GetTrayEntryChecked(SDL_TrayEntry *entry);</code></pre><h2>DESCRIPTION</h2>
<p>The entry must have been created with the <b>SDL_TRAYENTRY_CHECKBOX</b> flag.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>entry</i></dt> 
<dd>the entry to be read.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the entry is checked; false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTrayEntries</b>(3), <b>SDL_InsertTrayEntryAt</b>(3), <b>SDL_SetTrayEntryChecked</b>(3)</p>
