---
title: "SDL_HINT_JOYSTICK_HIDAPI_COMBINE_JOY_CONS(3)"
name: "sdl_hint_joystick_hidapi_combine_joy_cons"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi_combine_joy_cons/"
description: "SDL_HINT_JOYSTICK_HIDAPI_COMBINE_JOY_CONS – A variable controlling whether Nintendo Switch Joy-Con controllers will be combined into a single Pro-like controller when using the HIDAPI driver."
---

<p>SDL_HINT_JOYSTICK_HIDAPI_COMBINE_JOY_CONS – A variable controlling whether Nintendo Switch Joy-Con controllers will be combined into a single Pro-like controller when using the HIDAPI driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI_COMBINE_JOY_CONS "SDL_JOYSTICK_HIDAPI_COMBINE_JOY_CONS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Left and right Joy-Con controllers will not be combined and each will be a mini-gamepad.</p>
<p>• &quot;1&quot;: Left and right Joy-Con controllers will be combined into a single controller. (default)</p>
<p>This hint should be set before initializing joysticks and gamepads.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
