---
title: "SDL_HINT_APP_ID(3)"
name: "sdl_hint_app_id"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_app_id/"
description: "SDL_HINT_APP_ID – A variable setting the app ID string."
---

<p>SDL_HINT_APP_ID – A variable setting the app ID string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_APP_ID "SDL_APP_ID"</code></pre><h2>DESCRIPTION</h2>
<p>This string is used by desktop compositors to identify and group windows together, as well as match applications with associated desktop settings and icons.</p>
<p>This will override <b>SDL_PROP_APP_METADATA_IDENTIFIER_STRING</b>, if set by the application.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
