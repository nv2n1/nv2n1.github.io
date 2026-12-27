---
title: "SDL_HINT_GAMECONTROLLER_IGNORE_DEVICES_EXCEPT(3)"
name: "sdl_hint_gamecontroller_ignore_devices_except"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_gamecontroller_ignore_devices_except/"
description: "SDL_HINT_GAMECONTROLLER_IGNORE_DEVICES_EXCEPT – If set, all devices will be skipped when scanning for game controllers except for the ones listed in this variable."
---

<p>SDL_HINT_GAMECONTROLLER_IGNORE_DEVICES_EXCEPT – If set, all devices will be skipped when scanning for game controllers except for the ones listed in this variable.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_GAMECONTROLLER_IGNORE_DEVICES_EXCEPT "SDL_GAMECONTROLLER_IGNORE_DEVICES_EXCEPT"</code></pre><h2>DESCRIPTION</h2>
<p>The format of the string is a comma separated list of USB VID/PID pairs in hexadecimal form, e.g.</p>
<p>0xAAAA/0xBBBB,0xCCCC/0xDDDD</p>
<p>The variable can also take the form of &quot;@file&quot;, in which case the named file will be loaded and interpreted as the value of the variable.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
