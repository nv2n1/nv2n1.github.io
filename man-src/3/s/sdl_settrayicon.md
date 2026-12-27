---
title: "SDL_SetTrayIcon(3)"
name: "sdl_settrayicon"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settrayicon/"
description: "SDL_SetTrayIcon – Updates the system tray icon's icon."
---

<p>SDL_SetTrayIcon – Updates the system tray icon's icon.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
void SDL_SetTrayIcon(SDL_Tray *tray, SDL_Surface *icon);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>tray</i></dt> 
<dd>the tray icon to be updated.</dd> 
<dt><i>icon</i></dt> 
<dd>the new icon. May be NULL.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateTray</b>(3)</p>
