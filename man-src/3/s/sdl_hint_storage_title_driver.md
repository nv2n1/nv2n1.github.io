---
title: "SDL_HINT_STORAGE_TITLE_DRIVER(3)"
name: "sdl_hint_storage_title_driver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_storage_title_driver/"
description: "SDL_HINT_STORAGE_TITLE_DRIVER – A variable that specifies a backend to use for title storage."
---

<p>SDL_HINT_STORAGE_TITLE_DRIVER – A variable that specifies a backend to use for title storage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_STORAGE_TITLE_DRIVER "SDL_STORAGE_TITLE_DRIVER"</code></pre><h2>DESCRIPTION</h2>
<p>By default, SDL will try all available storage backends in a reasonable order until it finds one that can work, but this hint allows the app or user to force a specific target, such as &quot;pc&quot; if, say, you are on Steam but want to avoid SteamRemoteStorage for title data.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
