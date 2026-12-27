---
title: "SDL_GetSystemTheme(3)"
name: "sdl_getsystemtheme"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsystemtheme/"
description: "SDL_GetSystemTheme – Get the current system theme."
---

<p>SDL_GetSystemTheme – Get the current system theme.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_SystemTheme SDL_GetSystemTheme(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the current system theme, light, dark, or unknown.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
