---
title: "SDL_CreateTraySubmenu(3)"
name: "sdl_createtraysubmenu"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createtraysubmenu/"
description: "SDL_CreateTraySubmenu – Create a submenu for a system tray entry."
---

<p>SDL_CreateTraySubmenu – Create a submenu for a system tray entry.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
SDL_TrayMenu * SDL_CreateTraySubmenu(SDL_TrayEntry *entry);</code></pre><h2>DESCRIPTION</h2>
<p>This should be called at most once per tray entry.</p>
<p>This function does the same thing as <b>SDL_CreateTrayMenu</b>, except that it takes a <b>SDL_TrayEntry</b> instead of a <b>SDL_Tray</b>.</p>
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
<p><b>SDL_InsertTrayEntryAt</b>(3), <b>SDL_GetTraySubmenu</b>(3), <b>SDL_GetTrayMenuParentEntry</b>(3)</p>
