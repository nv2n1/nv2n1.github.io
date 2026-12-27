---
title: "SDL_HINT_VIDEO_WAYLAND_MODE_EMULATION(3)"
name: "sdl_hint_video_wayland_mode_emulation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_wayland_mode_emulation/"
description: "SDL_HINT_VIDEO_WAYLAND_MODE_EMULATION – A variable controlling whether video mode emulation is enabled under Wayland."
---

<p>SDL_HINT_VIDEO_WAYLAND_MODE_EMULATION – A variable controlling whether video mode emulation is enabled under Wayland.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_WAYLAND_MODE_EMULATION "SDL_VIDEO_WAYLAND_MODE_EMULATION"</code></pre><h2>DESCRIPTION</h2>
<p>When this hint is set, a standard set of emulated CVT video modes will be exposed for use by the application. If it is disabled, the only modes exposed will be the logical desktop size and, in the case of a scaled desktop, the native display resolution.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Video mode emulation is disabled.</p>
<p>• &quot;1&quot;: Video mode emulation is enabled. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
