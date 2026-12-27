---
title: "SDL_HINT_HIDAPI_IGNORE_DEVICES(3)"
name: "sdl_hint_hidapi_ignore_devices"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_hidapi_ignore_devices/"
description: "SDL_HINT_HIDAPI_IGNORE_DEVICES – A variable containing a list of devices to ignore in SDL_hid_enumerate()."
---

<p>SDL_HINT_HIDAPI_IGNORE_DEVICES – A variable containing a list of devices to ignore in <b>SDL_hid_enumerate</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_HIDAPI_IGNORE_DEVICES "SDL_HIDAPI_IGNORE_DEVICES"</code></pre><h2>DESCRIPTION</h2>
<p>The format of the string is a comma separated list of USB VID/PID pairs in hexadecimal form, e.g.</p>
<p><b>0xAAAA/0xBBBB,0xCCCC/0xDDDD</b></p>
<p>For example, to ignore the Shanwan DS3 controller and any Valve controller, you might use the string &quot;0x2563/0x0523,0x28de/0x0000&quot;</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
