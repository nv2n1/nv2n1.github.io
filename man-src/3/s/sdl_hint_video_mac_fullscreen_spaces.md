---
title: "SDL_HINT_VIDEO_MAC_FULLSCREEN_SPACES(3)"
name: "sdl_hint_video_mac_fullscreen_spaces"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_mac_fullscreen_spaces/"
description: "SDL_HINT_VIDEO_MAC_FULLSCREEN_SPACES – A variable that specifies the policy for fullscreen Spaces on macOS."
---

<p>SDL_HINT_VIDEO_MAC_FULLSCREEN_SPACES – A variable that specifies the policy for fullscreen Spaces on macOS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_MAC_FULLSCREEN_SPACES "SDL_VIDEO_MAC_FULLSCREEN_SPACES"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable Spaces support (FULLSCREEN_DESKTOP won't use them and <b>SDL_WINDOW_RESIZABLE</b> windows won't offer the &quot;fullscreen&quot; button on their titlebars).</p>
<p>• &quot;1&quot;: Enable Spaces support (FULLSCREEN_DESKTOP will use them and <b>SDL_WINDOW_RESIZABLE</b> windows will offer the &quot;fullscreen&quot; button on their titlebars). (default)</p>
<p>This hint should be set before creating a window.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
