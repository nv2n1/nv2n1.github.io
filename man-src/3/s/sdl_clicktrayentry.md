---
title: "SDL_ClickTrayEntry(3)"
name: "sdl_clicktrayentry"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_clicktrayentry/"
description: "SDL_ClickTrayEntry – Simulate a click on a tray entry."
---

<p>SDL_ClickTrayEntry – Simulate a click on a tray entry.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
void SDL_ClickTrayEntry(SDL_TrayEntry *entry);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>entry</i></dt> 
<dd>The entry to activate.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
