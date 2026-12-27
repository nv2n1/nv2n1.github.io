---
title: "SDL_HINT_ENABLE_STEAM_SCREEN_KEYBOARD(3)"
name: "sdl_hint_enable_steam_screen_keyboard"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_enable_steam_screen_keyboard/"
description: "SDL_HINT_ENABLE_STEAM_SCREEN_KEYBOARD – A variable that controls whether the Steam on-screen keyboard should be shown when text input is active."
---

<p>SDL_HINT_ENABLE_STEAM_SCREEN_KEYBOARD – A variable that controls whether the Steam on-screen keyboard should be shown when text input is active.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_ENABLE_STEAM_SCREEN_KEYBOARD "SDL_ENABLE_STEAM_SCREEN_KEYBOARD"</code></pre><h2>DESCRIPTION</h2>
<p>Steam will set this hint via environment variable for games launched in Big Picture mode. To override this you should call <b>SDL_SetHintWithPriority</b>() with priority <b>SDL_HINT_OVERRIDE</b>.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Do not show the Steam on-screen keyboard.</p>
<p>• &quot;1&quot;: Show the Steam on-screen keyboard.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.12.</p>
