---
title: "SDL_OnApplicationDidChangeStatusBarOrientation(3)"
name: "sdl_onapplicationdidchangestatusbarorientation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_onapplicationdidchangestatusbarorientation/"
description: "SDL_OnApplicationDidChangeStatusBarOrientation – Let iOS apps with external event handling report onApplicationDidChangeStatusBarOrientation."
---

<p>SDL_OnApplicationDidChangeStatusBarOrientation – Let iOS apps with external event handling report onApplicationDidChangeStatusBarOrientation.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
void SDL_OnApplicationDidChangeStatusBarOrientation(void);</code></pre><h2>DESCRIPTION</h2>
<p>This functions allows iOS apps that have their own event handling to hook into SDL to generate SDL events. This maps directly to an iOS-specific event, but since it doesn't do anything iOS-specific internally, it is available on all platforms, in case it might be useful for some specific paradigm. Most apps do not need to use this directly; SDL's internal event code will handle all this for windows created by <b>SDL_CreateWindow</b>!</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
