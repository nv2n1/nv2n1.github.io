---
title: "SDL_HINT_VIDEO_DISPLAY_PRIORITY(3)"
name: "sdl_hint_video_display_priority"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_display_priority/"
description: "SDL_HINT_VIDEO_DISPLAY_PRIORITY – A comma separated list containing the names of the displays that SDL should sort to the front of the display list."
---

<p>SDL_HINT_VIDEO_DISPLAY_PRIORITY – A comma separated list containing the names of the displays that SDL should sort to the front of the display list.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_DISPLAY_PRIORITY "SDL_VIDEO_DISPLAY_PRIORITY"</code></pre><h2>DESCRIPTION</h2>
<p>When this hint is set, displays with matching name strings will be prioritized in the list of displays, as exposed by calling <b>SDL_GetDisplays</b>(), with the first listed becoming the primary display. The naming convention can vary depending on the environment, but it is usually a connector name (e.g. 'DP-1', 'DP-2', 'HDMI-A-1', etc...).</p>
<p>On Wayland desktops, the connector names associated with displays can be found in the <b>name</b> property of the info output from <b>wayland-info -i wl_output</b>. On X11 desktops, the <b>xrandr</b> utility can be used to retrieve the connector names associated with displays.</p>
<p>This hint is currently supported on the following drivers:</p>
<p>• KMSDRM (kmsdrm)</p>
<p>• Wayland (wayland)</p>
<p>• X11 (x11)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
