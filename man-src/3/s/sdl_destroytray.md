---
title: "SDL_DestroyTray(3)"
name: "sdl_destroytray"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroytray/"
description: "SDL_DestroyTray – Destroys a tray object."
---

<p>SDL_DestroyTray – Destroys a tray object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
void SDL_DestroyTray(SDL_Tray *tray);</code></pre><h2>DESCRIPTION</h2>
<p>This also destroys all associated menus and entries.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>tray</i></dt> 
<dd>the tray icon to be destroyed.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateTray</b>(3)</p>
