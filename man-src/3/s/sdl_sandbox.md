---
title: "SDL_Sandbox(3)"
name: "sdl_sandbox"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sandbox/"
description: "SDL_Sandbox – Application sandbox environment."
---

<p>SDL_Sandbox – Application sandbox environment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
typedef enum SDL_Sandbox
{
    SDL_SANDBOX_NONE = 0,
    SDL_SANDBOX_UNKNOWN_CONTAINER,
    SDL_SANDBOX_FLATPAK,
    SDL_SANDBOX_SNAP,
    SDL_SANDBOX_MACOS
} SDL_Sandbox;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
