---
title: "SDL_GetTraySubmenu(3)"
name: "sdl_gettraysubmenu"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettraysubmenu/"
description: "SDL_GetTraySubmenu – Gets a previously created tray entry submenu."
---

<p>SDL_GetTraySubmenu – Gets a previously created tray entry submenu.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
SDL_TrayMenu * SDL_GetTraySubmenu(SDL_TrayEntry *entry);</code></pre><h2>DESCRIPTION</h2>
<p>You should have called <b>SDL_CreateTraySubmenu</b>() on the entry object. This function allows you to fetch it again later.</p>
<p>This function does the same thing as <b>SDL_GetTrayMenu</b>(), except that it takes a <b>SDL_TrayEntry</b> instead of a <b>SDL_Tray</b>.</p>
<p>A menu does not need to be destroyed; it will be destroyed with the tray.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>entry</i></dt> 
<dd>the tray entry to bind the menu to.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the newly created menu.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_InsertTrayEntryAt</b>(3), <b>SDL_CreateTraySubmenu</b>(3)</p>
