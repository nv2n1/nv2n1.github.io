---
title: "SDL_GetTrayMenuParentEntry(3)"
name: "sdl_gettraymenuparententry"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettraymenuparententry/"
description: "SDL_GetTrayMenuParentEntry – Gets the entry for which the menu is a submenu, if the current menu is a submenu."
---

<p>SDL_GetTrayMenuParentEntry – Gets the entry for which the menu is a submenu, if the current menu is a submenu.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
SDL_TrayEntry * SDL_GetTrayMenuParentEntry(SDL_TrayMenu *menu);</code></pre><h2>DESCRIPTION</h2>
<p>Either this function or <b>SDL_GetTrayMenuParentTray</b>() will return non-NULL for any given menu.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>menu</i></dt> 
<dd>the menu for which to get the parent entry.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the parent entry, or NULL if this menu is not a submenu.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateTraySubmenu</b>(3), <b>SDL_GetTrayMenuParentTray</b>(3)</p>
