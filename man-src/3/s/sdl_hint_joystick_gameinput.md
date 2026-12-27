---
title: "SDL_HINT_JOYSTICK_GAMEINPUT(3)"
name: "sdl_hint_joystick_gameinput"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_gameinput/"
description: "SDL_HINT_JOYSTICK_GAMEINPUT – A variable controlling whether GameInput should be used for controller handling on Windows."
---

<p>SDL_HINT_JOYSTICK_GAMEINPUT – A variable controlling whether GameInput should be used for controller handling on Windows.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_GAMEINPUT "SDL_JOYSTICK_GAMEINPUT"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: GameInput is not used.</p>
<p>• &quot;1&quot;: GameInput is used.</p>
<p>The default is &quot;1&quot; on GDK platforms, and &quot;0&quot; otherwise.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
