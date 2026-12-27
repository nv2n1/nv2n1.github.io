---
title: "SDL_SetTrayEntryChecked(3)"
name: "sdl_settrayentrychecked"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settrayentrychecked/"
description: "SDL_SetTrayEntryChecked – Sets whether or not an entry is checked."
---

<p>SDL_SetTrayEntryChecked – Sets whether or not an entry is checked.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
void SDL_SetTrayEntryChecked(SDL_TrayEntry *entry, bool checked);</code></pre><h2>DESCRIPTION</h2>
<p>The entry must have been created with the <b>SDL_TRAYENTRY_CHECKBOX</b> flag.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>entry</i></dt> 
<dd>the entry to be updated.</dd> 
<dt><i>checked</i></dt> 
<dd>true if the entry should be checked; false otherwise.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTrayEntries</b>(3), <b>SDL_InsertTrayEntryAt</b>(3), <b>SDL_GetTrayEntryChecked</b>(3)</p>
