---
title: "SDL_HINT_JOYSTICK_HIDAPI_STEAM_HOME_LED(3)"
name: "sdl_hint_joystick_hidapi_steam_home_led"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi_steam_home_led/"
description: "SDL_HINT_JOYSTICK_HIDAPI_STEAM_HOME_LED – A variable controlling whether the Steam button LED should be turned on when a Steam controller is opened."
---

<p>SDL_HINT_JOYSTICK_HIDAPI_STEAM_HOME_LED – A variable controlling whether the Steam button LED should be turned on when a Steam controller is opened.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI_STEAM_HOME_LED "SDL_JOYSTICK_HIDAPI_STEAM_HOME_LED"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Steam button LED is turned off.</p>
<p>• &quot;1&quot;: Steam button LED is turned on.</p>
<p>By default the Steam button LED state is not changed. This hint can also be set to a floating point value between 0.0 and 1.0 which controls the brightness of the Steam button LED.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
