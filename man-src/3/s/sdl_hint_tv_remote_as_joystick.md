---
title: "SDL_HINT_TV_REMOTE_AS_JOYSTICK(3)"
name: "sdl_hint_tv_remote_as_joystick"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_tv_remote_as_joystick/"
description: "SDL_HINT_TV_REMOTE_AS_JOYSTICK – A variable controlling whether the Android / tvOS remotes should be listed as joystick devices, instead of sending keyboard events."
---

<p>SDL_HINT_TV_REMOTE_AS_JOYSTICK – A variable controlling whether the Android / tvOS remotes should be listed as joystick devices, instead of sending keyboard events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_TV_REMOTE_AS_JOYSTICK "SDL_TV_REMOTE_AS_JOYSTICK"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Remotes send enter/escape/arrow key events.</p>
<p>• &quot;1&quot;: Remotes are available as 2 axis, 2 button joysticks. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
