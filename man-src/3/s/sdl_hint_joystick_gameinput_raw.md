---
title: "SDL_HINT_JOYSTICK_GAMEINPUT_RAW(3)"
name: "sdl_hint_joystick_gameinput_raw"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_gameinput_raw/"
description: "SDL_HINT_JOYSTICK_GAMEINPUT_RAW – A variable controlling whether GameInput should be used for handling GIP devices that require raw report processing, but aren't supported by HIDRAW, such as Xbox One Guitars."
---

<p>SDL_HINT_JOYSTICK_GAMEINPUT_RAW – A variable controlling whether GameInput should be used for handling GIP devices that require raw report processing, but aren't supported by HIDRAW, such as Xbox One Guitars.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_GAMEINPUT_RAW "SDL_JOYSTICK_GAMEINPUT_RAW"</code></pre><h2>DESCRIPTION</h2>
<p>Note that this is only supported with GameInput 3 or newer.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: GameInput is not used to handle raw GIP devices.</p>
<p>• &quot;1&quot;: GameInput is used.</p>
<p>The default is &quot;1&quot; when using GameInput 3 or newer, and is &quot;0&quot; otherwise.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.4.</p>
