---
title: "SDL_HINT_JOYSTICK_WGI(3)"
name: "sdl_hint_joystick_wgi"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_wgi/"
description: "SDL_HINT_JOYSTICK_WGI – A variable controlling whether Windows.Gaming.Input should be used for controller handling."
---

<p>SDL_HINT_JOYSTICK_WGI – A variable controlling whether Windows.Gaming.Input should be used for controller handling.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_WGI "SDL_JOYSTICK_WGI"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: WGI is not used. (default)</p>
<p>• &quot;1&quot;: WGI is used.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
