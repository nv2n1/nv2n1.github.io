---
title: "SDL_HINT_JOYSTICK_HIDAPI_GIP_RESET_FOR_METADATA(3)"
name: "sdl_hint_joystick_hidapi_gip_reset_for_metadata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi_gip_reset_for_metadata/"
description: "SDL_HINT_JOYSTICK_HIDAPI_GIP_RESET_FOR_METADATA – A variable controlling whether the new HIDAPI driver for wired Xbox One (GIP) controllers should reset the controller if it can't get the metadata from the controller."
---

<p>SDL_HINT_JOYSTICK_HIDAPI_GIP_RESET_FOR_METADATA – A variable controlling whether the new HIDAPI driver for wired Xbox One (GIP) controllers should reset the controller if it can't get the metadata from the controller.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI_GIP_RESET_FOR_METADATA "SDL_JOYSTICK_HIDAPI_GIP_RESET_FOR_METADATA"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Assume this is a generic controller.</p>
<p>• &quot;1&quot;: Reset the controller to get metadata.</p>
<p>By default the controller is reset. This is so we can properly detect the controller type.</p>
<p>This hint should be set before initializing joysticks and gamepads.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
