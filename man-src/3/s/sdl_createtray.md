---
title: "SDL_CreateTray(3)"
name: "sdl_createtray"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createtray/"
description: "SDL_CreateTray – Create an icon to be placed in the operating system's tray, or equivalent."
---

<p>SDL_CreateTray – Create an icon to be placed in the operating system's tray, or equivalent.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
SDL_Tray * SDL_CreateTray(SDL_Surface *icon, const char *tooltip);</code></pre><h2>DESCRIPTION</h2>
<p>Many platforms advise not using a system tray unless persistence is a necessary feature. Avoid needlessly creating a tray icon, as the user may feel like it clutters their interface.</p>
<p>Using tray icons require the video subsystem.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>icon</i></dt> 
<dd>a surface to be used as icon. May be NULL.</dd> 
<dt><i>tooltip</i></dt> 
<dd>a tooltip to be displayed when the mouse hovers the icon in UTF-8 encoding. Not supported on all platforms. May be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns The newly created system tray icon.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateTrayMenu</b>(3), <b>SDL_GetTrayMenu</b>(3), <b>SDL_DestroyTray</b>(3)</p>
