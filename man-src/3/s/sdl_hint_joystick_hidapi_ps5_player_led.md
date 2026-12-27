---
title: "SDL_HINT_JOYSTICK_HIDAPI_PS5_PLAYER_LED(3)"
name: "sdl_hint_joystick_hidapi_ps5_player_led"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi_ps5_player_led/"
description: "SDL_HINT_JOYSTICK_HIDAPI_PS5_PLAYER_LED – A variable controlling whether the player LEDs should be lit to indicate which player is associated with a PS5 controller."
---

<p>SDL_HINT_JOYSTICK_HIDAPI_PS5_PLAYER_LED – A variable controlling whether the player LEDs should be lit to indicate which player is associated with a PS5 controller.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI_PS5_PLAYER_LED "SDL_JOYSTICK_HIDAPI_PS5_PLAYER_LED"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: player LEDs are not enabled.</p>
<p>• &quot;1&quot;: player LEDs are enabled. (default)</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
