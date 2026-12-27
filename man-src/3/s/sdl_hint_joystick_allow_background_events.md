---
title: "SDL_HINT_JOYSTICK_ALLOW_BACKGROUND_EVENTS(3)"
name: "sdl_hint_joystick_allow_background_events"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_allow_background_events/"
description: "SDL_HINT_JOYSTICK_ALLOW_BACKGROUND_EVENTS – A variable that lets you enable joystick (and gamecontroller) events even when your app is in the background."
---

<p>SDL_HINT_JOYSTICK_ALLOW_BACKGROUND_EVENTS – A variable that lets you enable joystick (and gamecontroller) events even when your app is in the background.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_ALLOW_BACKGROUND_EVENTS "SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable joystick &amp; gamecontroller input events when the application is in the background. (default)</p>
<p>• &quot;1&quot;: Enable joystick &amp; gamecontroller input events when the application is in the background.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
