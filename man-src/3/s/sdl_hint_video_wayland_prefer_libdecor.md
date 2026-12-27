---
title: "SDL_HINT_VIDEO_WAYLAND_PREFER_LIBDECOR(3)"
name: "sdl_hint_video_wayland_prefer_libdecor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_wayland_prefer_libdecor/"
description: "SDL_HINT_VIDEO_WAYLAND_PREFER_LIBDECOR – A variable controlling whether the libdecor Wayland backend is preferred over native decorations."
---

<p>SDL_HINT_VIDEO_WAYLAND_PREFER_LIBDECOR – A variable controlling whether the libdecor Wayland backend is preferred over native decorations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_WAYLAND_PREFER_LIBDECOR "SDL_VIDEO_WAYLAND_PREFER_LIBDECOR"</code></pre><h2>DESCRIPTION</h2>
<p>When this hint is set, libdecor will be used to provide window decorations, even if xdg-decoration is available. (Note that, by default, libdecor will use xdg-decoration itself if available).</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: libdecor is enabled only if server-side decorations are unavailable. (default)</p>
<p>• &quot;1&quot;: libdecor is always enabled if available.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
