---
title: "SDL_HINT_JOYSTICK_HIDAPI_XBOX_ONE_HOME_LED(3)"
name: "sdl_hint_joystick_hidapi_xbox_one_home_led"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi_xbox_one_home_led/"
description: "SDL_HINT_JOYSTICK_HIDAPI_XBOX_ONE_HOME_LED – A variable controlling whether the Home button LED should be turned on when an Xbox One controller is opened."
---

<p>SDL_HINT_JOYSTICK_HIDAPI_XBOX_ONE_HOME_LED – A variable controlling whether the Home button LED should be turned on when an Xbox One controller is opened.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI_XBOX_ONE_HOME_LED "SDL_JOYSTICK_HIDAPI_XBOX_ONE_HOME_LED"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Home button LED is turned off.</p>
<p>• &quot;1&quot;: Home button LED is turned on.</p>
<p>By default the Home button LED state is not changed. This hint can also be set to a floating point value between 0.0 and 1.0 which controls the brightness of the Home button LED. The default brightness is 0.4.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
