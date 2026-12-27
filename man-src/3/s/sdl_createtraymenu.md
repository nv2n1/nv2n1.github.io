---
title: "SDL_CreateTrayMenu(3)"
name: "sdl_createtraymenu"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createtraymenu/"
description: "SDL_CreateTrayMenu – Create a menu for a system tray."
---

<p>SDL_CreateTrayMenu – Create a menu for a system tray.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
SDL_TrayMenu * SDL_CreateTrayMenu(SDL_Tray *tray);</code></pre><h2>DESCRIPTION</h2>
<p>This should be called at most once per tray icon.</p>
<p>This function does the same thing as <b>SDL_CreateTraySubmenu</b>(), except that it takes a <b>SDL_Tray</b> instead of a <b>SDL_TrayEntry</b>.</p>
<p>A menu does not need to be destroyed; it will be destroyed with the tray.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>tray</i></dt> 
<dd>the tray to bind the menu to.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the newly created menu.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateTray</b>(3), <b>SDL_GetTrayMenu</b>(3), <b>SDL_GetTrayMenuParentTray</b>(3)</p>
