---
title: "SDL_HINT_VIDEO_WAYLAND_SCALE_TO_DISPLAY(3)"
name: "sdl_hint_video_wayland_scale_to_display"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_wayland_scale_to_display/"
description: "SDL_HINT_VIDEO_WAYLAND_SCALE_TO_DISPLAY – A variable forcing non-DPI-aware Wayland windows to output at 1:1 scaling."
---

<p>SDL_HINT_VIDEO_WAYLAND_SCALE_TO_DISPLAY – A variable forcing non-DPI-aware Wayland windows to output at 1:1 scaling.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_WAYLAND_SCALE_TO_DISPLAY "SDL_VIDEO_WAYLAND_SCALE_TO_DISPLAY"</code></pre><h2>DESCRIPTION</h2>
<p>This must be set before initializing the video subsystem.</p>
<p>When this hint is set, Wayland windows that are not flagged as being DPI-aware will be output with scaling designed to force 1:1 pixel mapping.</p>
<p>This is intended to allow legacy applications to be displayed without desktop scaling being applied, and has issues with certain display configurations, as this forces the window to behave in a way that Wayland desktops were not designed to accommodate:</p>
<p>• Rounding errors can result with odd window sizes and/or desktop scales, which can cause the window contents to appear slightly blurry.</p>
<p>• Positioning the window may be imprecise due to unit conversions and rounding.</p>
<p>• The window may be unusably small on scaled desktops.</p>
<p>• The window may jump in size when moving between displays of different scale factors.</p>
<p>• Displays may appear to overlap when using a multi-monitor setup with scaling enabled.</p>
<p>• Possible loss of cursor precision due to the logical size of the window being reduced.</p>
<p>New applications should be designed with proper DPI awareness handling instead of enabling this.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Windows will be scaled normally.</p>
<p>• &quot;1&quot;: Windows will be forced to scale to achieve 1:1 output.</p>
<p>This hint should be set before creating a window.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
