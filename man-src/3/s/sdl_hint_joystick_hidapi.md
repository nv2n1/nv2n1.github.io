---
title: "SDL_HINT_JOYSTICK_HIDAPI(3)"
name: "sdl_hint_joystick_hidapi"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi/"
description: "SDL_HINT_JOYSTICK_HIDAPI – A variable controlling whether the HIDAPI joystick drivers should be used."
---

<p>SDL_HINT_JOYSTICK_HIDAPI – A variable controlling whether the HIDAPI joystick drivers should be used.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI "SDL_JOYSTICK_HIDAPI"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: HIDAPI drivers are not used.</p>
<p>• &quot;1&quot;: HIDAPI drivers are used. (default)</p>
<p>This variable is the default for all drivers, but can be overridden by the hints for specific drivers below.</p>
<p>This hint should be set before initializing joysticks and gamepads.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
