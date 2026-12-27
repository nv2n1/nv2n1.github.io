---
title: "SDL_HINT_VIDEO_MAC_FULLSCREEN_MENU_VISIBILITY(3)"
name: "sdl_hint_video_mac_fullscreen_menu_visibility"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_mac_fullscreen_menu_visibility/"
description: "SDL_HINT_VIDEO_MAC_FULLSCREEN_MENU_VISIBILITY – A variable that specifies the menu visibility when a window is fullscreen in Spaces on macOS."
---

<p>SDL_HINT_VIDEO_MAC_FULLSCREEN_MENU_VISIBILITY – A variable that specifies the menu visibility when a window is fullscreen in Spaces on macOS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_MAC_FULLSCREEN_MENU_VISIBILITY "SDL_VIDEO_MAC_FULLSCREEN_MENU_VISIBILITY"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: The menu will be hidden when the window is in a fullscreen space, and not accessible by moving the mouse to the top of the screen.</p>
<p>• &quot;1&quot;: The menu will be accessible when the window is in a fullscreen space.</p>
<p>• &quot;auto&quot;: The menu will be hidden if fullscreen mode was toggled on programmatically via <b>SDL_SetWindowFullscreen()</b>, and accessible if fullscreen was entered via the &quot;fullscreen&quot; button on the window title bar. (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
