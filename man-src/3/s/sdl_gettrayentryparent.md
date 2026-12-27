---
title: "SDL_GetTrayEntryParent(3)"
name: "sdl_gettrayentryparent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettrayentryparent/"
description: "SDL_GetTrayEntryParent – Gets the menu containing a certain tray entry."
---

<p>SDL_GetTrayEntryParent – Gets the menu containing a certain tray entry.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
SDL_TrayMenu * SDL_GetTrayEntryParent(SDL_TrayEntry *entry);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>entry</i></dt> 
<dd>the entry for which to get the parent menu.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the parent menu.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_InsertTrayEntryAt</b>(3)</p>
