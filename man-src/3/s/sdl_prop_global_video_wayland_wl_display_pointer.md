---
title: "SDL_PROP_GLOBAL_VIDEO_WAYLAND_WL_DISPLAY_POINTER(3)"
name: "sdl_prop_global_video_wayland_wl_display_pointer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_prop_global_video_wayland_wl_display_pointer/"
description: "SDL_PROP_GLOBAL_VIDEO_WAYLAND_WL_DISPLAY_POINTER – The pointer to the global wl_display object used by the Wayland video backend."
---

<p>SDL_PROP_GLOBAL_VIDEO_WAYLAND_WL_DISPLAY_POINTER – The pointer to the global <b>wl_display</b> object used by the Wayland video backend.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
#define SDL_PROP_GLOBAL_VIDEO_WAYLAND_WL_DISPLAY_POINTER "SDL.video.wayland.wl_display"</code></pre><h2>DESCRIPTION</h2>
<p>Can be set before the video subsystem is initialized to import an external <b>wl_display</b> object from an application or toolkit for use in SDL, or read after initialization to export the <b>wl_display</b> used by the Wayland video backend. Setting this property after the video subsystem has been initialized has no effect, and reading it when the video subsystem is uninitialized will either return the user provided value, if one was set prior to initialization, or NULL. See docs/README-wayland.md for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
