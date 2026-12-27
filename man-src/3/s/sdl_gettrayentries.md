---
title: "SDL_GetTrayEntries(3)"
name: "sdl_gettrayentries"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettrayentries/"
description: "SDL_GetTrayEntries – Returns a list of entries in the menu, in order."
---

<p>SDL_GetTrayEntries – Returns a list of entries in the menu, in order.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
const SDL_TrayEntry ** SDL_GetTrayEntries(SDL_TrayMenu *menu, int *count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>menu</i></dt> 
<dd>The menu to get entries from.</dd> 
<dt><i>count</i></dt> 
<dd>An optional pointer to obtain the number of entries in the menu.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><i></i>) Returns a NULL-terminated list of entries within the given menu. The pointer becomes invalid when any function that inserts or deletes entries in the menu is called.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RemoveTrayEntry</b>(3), <b>SDL_InsertTrayEntryAt</b>(3)</p>
