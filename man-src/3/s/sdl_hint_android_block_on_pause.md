---
title: "SDL_HINT_ANDROID_BLOCK_ON_PAUSE(3)"
name: "sdl_hint_android_block_on_pause"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_android_block_on_pause/"
description: "SDL_HINT_ANDROID_BLOCK_ON_PAUSE – A variable to control whether the event loop will block itself when the app is paused."
---

<p>SDL_HINT_ANDROID_BLOCK_ON_PAUSE – A variable to control whether the event loop will block itself when the app is paused.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_ANDROID_BLOCK_ON_PAUSE "SDL_ANDROID_BLOCK_ON_PAUSE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Non blocking.</p>
<p>• &quot;1&quot;: Blocking. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
