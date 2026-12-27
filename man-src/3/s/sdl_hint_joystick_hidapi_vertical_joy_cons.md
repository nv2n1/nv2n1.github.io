---
title: "SDL_HINT_JOYSTICK_HIDAPI_VERTICAL_JOY_CONS(3)"
name: "sdl_hint_joystick_hidapi_vertical_joy_cons"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi_vertical_joy_cons/"
description: "SDL_HINT_JOYSTICK_HIDAPI_VERTICAL_JOY_CONS – A variable controlling whether Nintendo Switch Joy-Con controllers will be in vertical mode when using the HIDAPI driver."
---

<p>SDL_HINT_JOYSTICK_HIDAPI_VERTICAL_JOY_CONS – A variable controlling whether Nintendo Switch Joy-Con controllers will be in vertical mode when using the HIDAPI driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI_VERTICAL_JOY_CONS "SDL_JOYSTICK_HIDAPI_VERTICAL_JOY_CONS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Left and right Joy-Con controllers will not be in vertical mode. (default)</p>
<p>• &quot;1&quot;: Left and right Joy-Con controllers will be in vertical mode.</p>
<p>This hint should be set before opening a Joy-Con controller.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
