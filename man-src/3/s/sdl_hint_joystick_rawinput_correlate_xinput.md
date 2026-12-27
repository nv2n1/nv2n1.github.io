---
title: "SDL_HINT_JOYSTICK_RAWINPUT_CORRELATE_XINPUT(3)"
name: "sdl_hint_joystick_rawinput_correlate_xinput"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_rawinput_correlate_xinput/"
description: "SDL_HINT_JOYSTICK_RAWINPUT_CORRELATE_XINPUT – A variable controlling whether the RAWINPUT driver should pull correlated data from XInput."
---

<p>SDL_HINT_JOYSTICK_RAWINPUT_CORRELATE_XINPUT – A variable controlling whether the RAWINPUT driver should pull correlated data from XInput.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_RAWINPUT_CORRELATE_XINPUT "SDL_JOYSTICK_RAWINPUT_CORRELATE_XINPUT"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: RAWINPUT driver will only use data from raw input APIs.</p>
<p>• &quot;1&quot;: RAWINPUT driver will also pull data from XInput and Windows.Gaming.Input, providing better trigger axes, guide button presses, and rumble support for Xbox controllers. (default)</p>
<p>This hint should be set before a gamepad is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
