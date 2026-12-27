---
title: "SDL_HINT_VIDEO_WAYLAND_ALLOW_LIBDECOR(3)"
name: "sdl_hint_video_wayland_allow_libdecor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_wayland_allow_libdecor/"
description: "SDL_HINT_VIDEO_WAYLAND_ALLOW_LIBDECOR – A variable controlling whether the libdecor Wayland backend is allowed to be used."
---

<p>SDL_HINT_VIDEO_WAYLAND_ALLOW_LIBDECOR – A variable controlling whether the libdecor Wayland backend is allowed to be used.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_WAYLAND_ALLOW_LIBDECOR "SDL_VIDEO_WAYLAND_ALLOW_LIBDECOR"</code></pre><h2>DESCRIPTION</h2>
<p>libdecor is used over xdg-shell when xdg-decoration protocol is unavailable.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: libdecor use is disabled.</p>
<p>• &quot;1&quot;: libdecor use is enabled. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
