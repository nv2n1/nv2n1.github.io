---
title: "SDL_HINT_JOYSTICK_DIRECTINPUT(3)"
name: "sdl_hint_joystick_directinput"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_directinput/"
description: "SDL_HINT_JOYSTICK_DIRECTINPUT – A variable controlling whether DirectInput should be used for controllers."
---

<p>SDL_HINT_JOYSTICK_DIRECTINPUT – A variable controlling whether DirectInput should be used for controllers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_DIRECTINPUT "SDL_JOYSTICK_DIRECTINPUT"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable DirectInput detection.</p>
<p>• &quot;1&quot;: Enable DirectInput detection. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
