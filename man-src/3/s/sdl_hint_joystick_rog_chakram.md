---
title: "SDL_HINT_JOYSTICK_ROG_CHAKRAM(3)"
name: "sdl_hint_joystick_rog_chakram"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_rog_chakram/"
description: "SDL_HINT_JOYSTICK_ROG_CHAKRAM – A variable controlling whether the ROG Chakram mice should show up as joysticks."
---

<p>SDL_HINT_JOYSTICK_ROG_CHAKRAM – A variable controlling whether the ROG Chakram mice should show up as joysticks.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_ROG_CHAKRAM "SDL_JOYSTICK_ROG_CHAKRAM"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: ROG Chakram mice do not show up as joysticks. (default)</p>
<p>• &quot;1&quot;: ROG Chakram mice show up as joysticks.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
