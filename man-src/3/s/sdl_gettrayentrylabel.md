---
title: "SDL_GetTrayEntryLabel(3)"
name: "sdl_gettrayentrylabel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettrayentrylabel/"
description: "SDL_GetTrayEntryLabel – Gets the label of an entry."
---

<p>SDL_GetTrayEntryLabel – Gets the label of an entry.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
const char * SDL_GetTrayEntryLabel(SDL_TrayEntry *entry);</code></pre><h2>DESCRIPTION</h2>
<p>If the returned value is NULL, the entry is a separator.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>entry</i></dt> 
<dd>the entry to be read.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the label of the entry in UTF-8 encoding.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTrayEntries</b>(3), <b>SDL_InsertTrayEntryAt</b>(3), <b>SDL_SetTrayEntryLabel</b>(3)</p>
