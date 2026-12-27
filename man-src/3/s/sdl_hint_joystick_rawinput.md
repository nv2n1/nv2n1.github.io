---
title: "SDL_HINT_JOYSTICK_RAWINPUT(3)"
name: "sdl_hint_joystick_rawinput"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_rawinput/"
description: "SDL_HINT_JOYSTICK_RAWINPUT – A variable controlling whether the RAWINPUT joystick drivers should be used for better handling XInput-capable devices."
---

<p>SDL_HINT_JOYSTICK_RAWINPUT – A variable controlling whether the RAWINPUT joystick drivers should be used for better handling XInput-capable devices.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_RAWINPUT "SDL_JOYSTICK_RAWINPUT"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: RAWINPUT drivers are not used. (default)</p>
<p>• &quot;1&quot;: RAWINPUT drivers are used.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
