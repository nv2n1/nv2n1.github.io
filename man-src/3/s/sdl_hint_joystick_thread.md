---
title: "SDL_HINT_JOYSTICK_THREAD(3)"
name: "sdl_hint_joystick_thread"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_thread/"
description: "SDL_HINT_JOYSTICK_THREAD – A variable controlling whether a separate thread should be used for handling joystick detection and raw input messages on Windows."
---

<p>SDL_HINT_JOYSTICK_THREAD – A variable controlling whether a separate thread should be used for handling joystick detection and raw input messages on Windows.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_THREAD "SDL_JOYSTICK_THREAD"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: A separate thread is not used.</p>
<p>• &quot;1&quot;: A separate thread is used for handling raw input messages. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
