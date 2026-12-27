---
title: "SDL_HINT_EVDEV_DEVICES(3)"
name: "sdl_hint_evdev_devices"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_evdev_devices/"
description: "SDL_HINT_EVDEV_DEVICES – A variable containing a list of evdev devices to use if udev is not available."
---

<p>SDL_HINT_EVDEV_DEVICES – A variable containing a list of evdev devices to use if udev is not available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_EVDEV_DEVICES "SDL_EVDEV_DEVICES"</code></pre><h2>DESCRIPTION</h2>
<p>The list of devices is in the form:</p>
<p>deviceclass:path[,deviceclass:path[,...]]</p>
<p>where device class is an integer representing the <b>SDL_UDEV_deviceclass</b> and path is the full path to the event device.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
