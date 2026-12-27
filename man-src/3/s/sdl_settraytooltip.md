---
title: "SDL_SetTrayTooltip(3)"
name: "sdl_settraytooltip"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settraytooltip/"
description: "SDL_SetTrayTooltip – Updates the system tray icon's tooltip."
---

<p>SDL_SetTrayTooltip – Updates the system tray icon's tooltip.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
void SDL_SetTrayTooltip(SDL_Tray *tray, const char *tooltip);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>tray</i></dt> 
<dd>the tray icon to be updated.</dd> 
<dt><i>tooltip</i></dt> 
<dd>the new tooltip in UTF-8 encoding. May be NULL.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateTray</b>(3)</p>
