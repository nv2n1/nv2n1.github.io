---
title: "SDL_RemoveTrayEntry(3)"
name: "sdl_removetrayentry"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_removetrayentry/"
description: "SDL_RemoveTrayEntry – Removes a tray entry."
---

<p>SDL_RemoveTrayEntry – Removes a tray entry.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
void SDL_RemoveTrayEntry(SDL_TrayEntry *entry);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>entry</i></dt> 
<dd>The entry to be deleted.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTrayEntries</b>(3), <b>SDL_InsertTrayEntryAt</b>(3)</p>
