---
title: "SDL_HINT_ROG_GAMEPAD_MICE_EXCLUDED(3)"
name: "sdl_hint_rog_gamepad_mice_excluded"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_rog_gamepad_mice_excluded/"
description: "SDL_HINT_ROG_GAMEPAD_MICE_EXCLUDED – A variable containing a list of devices that are not ROG gamepad capable mice."
---

<p>SDL_HINT_ROG_GAMEPAD_MICE_EXCLUDED – A variable containing a list of devices that are not ROG gamepad capable mice.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_ROG_GAMEPAD_MICE_EXCLUDED "SDL_ROG_GAMEPAD_MICE_EXCLUDED"</code></pre><h2>DESCRIPTION</h2>
<p>This will override <b>SDL_HINT_ROG_GAMEPAD_MICE</b> and the built in device list.</p>
<p>The format of the string is a comma separated list of USB VID/PID pairs in hexadecimal form, e.g.</p>
<p><b>0xAAAA/0xBBBB,0xCCCC/0xDDDD</b></p>
<p>The variable can also take the form of &quot;@file&quot;, in which case the named file will be loaded and interpreted as the value of the variable.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
