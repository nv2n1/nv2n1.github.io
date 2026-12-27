---
title: "SDL_HINT_APP_NAME(3)"
name: "sdl_hint_app_name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_app_name/"
description: "SDL_HINT_APP_NAME – A variable setting the application name."
---

<p>SDL_HINT_APP_NAME – A variable setting the application name.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_APP_NAME "SDL_APP_NAME"</code></pre><h2>DESCRIPTION</h2>
<p>This hint lets you specify the application name sent to the OS when required. For example, this will often appear in volume control applets for audio streams, and in lists of applications which are inhibiting the screensaver. You should use a string that describes your program (&quot;My Game 2: The Revenge&quot;)</p>
<p>This will override <b>SDL_PROP_APP_METADATA_NAME_STRING</b>, if set by the application.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
