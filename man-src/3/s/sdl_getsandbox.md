---
title: "SDL_GetSandbox(3)"
name: "sdl_getsandbox"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsandbox/"
description: "SDL_GetSandbox – Get the application sandbox environment, if any."
---

<p>SDL_GetSandbox – Get the application sandbox environment, if any.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
SDL_Sandbox SDL_GetSandbox(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the application sandbox environment or <b>SDL_SANDBOX_NONE</b> if the application is not running in a sandbox environment.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
