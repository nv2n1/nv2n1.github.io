---
title: "SDL_HINT_APPLE_TV_REMOTE_ALLOW_ROTATION(3)"
name: "sdl_hint_apple_tv_remote_allow_rotation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_apple_tv_remote_allow_rotation/"
description: "SDL_HINT_APPLE_TV_REMOTE_ALLOW_ROTATION – A variable controlling whether the Apple TV remote's joystick axes will automatically match the rotation of the remote."
---

<p>SDL_HINT_APPLE_TV_REMOTE_ALLOW_ROTATION – A variable controlling whether the Apple TV remote's joystick axes will automatically match the rotation of the remote.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_APPLE_TV_REMOTE_ALLOW_ROTATION "SDL_APPLE_TV_REMOTE_ALLOW_ROTATION"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Remote orientation does not affect joystick axes. (default)</p>
<p>• &quot;1&quot;: Joystick axes are based on the orientation of the remote.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
