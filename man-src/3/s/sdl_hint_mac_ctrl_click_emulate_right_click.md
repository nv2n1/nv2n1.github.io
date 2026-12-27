---
title: "SDL_HINT_MAC_CTRL_CLICK_EMULATE_RIGHT_CLICK(3)"
name: "sdl_hint_mac_ctrl_click_emulate_right_click"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mac_ctrl_click_emulate_right_click/"
description: "SDL_HINT_MAC_CTRL_CLICK_EMULATE_RIGHT_CLICK – A variable that determines whether Ctrl+Click should generate a right-click event on macOS."
---

<p>SDL_HINT_MAC_CTRL_CLICK_EMULATE_RIGHT_CLICK – A variable that determines whether Ctrl+Click should generate a right-click event on macOS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MAC_CTRL_CLICK_EMULATE_RIGHT_CLICK "SDL_MAC_CTRL_CLICK_EMULATE_RIGHT_CLICK"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Ctrl+Click does not generate a right mouse button click event. (default)</p>
<p>• &quot;1&quot;: Ctrl+Click generated a right mouse button click event.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
