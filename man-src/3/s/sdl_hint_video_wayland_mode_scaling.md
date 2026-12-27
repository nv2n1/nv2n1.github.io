---
title: "SDL_HINT_VIDEO_WAYLAND_MODE_SCALING(3)"
name: "sdl_hint_video_wayland_mode_scaling"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_wayland_mode_scaling/"
description: "SDL_HINT_VIDEO_WAYLAND_MODE_SCALING – A variable controlling how modes with a non-native aspect ratio are displayed under Wayland."
---

<p>SDL_HINT_VIDEO_WAYLAND_MODE_SCALING – A variable controlling how modes with a non-native aspect ratio are displayed under Wayland.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_WAYLAND_MODE_SCALING "SDL_VIDEO_WAYLAND_MODE_SCALING"</code></pre><h2>DESCRIPTION</h2>
<p>When this hint is set, the requested scaling will be used when displaying fullscreen video modes that don't match the display's native aspect ratio. This is contingent on compositor viewport support.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;aspect&quot; - Video modes will be displayed scaled, in their proper aspect ratio, with black bars.</p>
<p>• &quot;stretch&quot; - Video modes will be scaled to fill the entire display. (default)</p>
<p>• &quot;none&quot; - Video modes will be displayed as 1:1 with no scaling.</p>
<p>This hint should be set before creating a window.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
