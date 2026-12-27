---
title: "SDL_ReloadGamepadMappings(3)"
name: "sdl_reloadgamepadmappings"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_reloadgamepadmappings/"
description: "SDL_ReloadGamepadMappings – Reinitialize the SDL mapping database to its initial state."
---

<p>SDL_ReloadGamepadMappings – Reinitialize the SDL mapping database to its initial state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_ReloadGamepadMappings(void);</code></pre><h2>DESCRIPTION</h2>
<p>This will generate gamepad events as needed if device mappings change.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
