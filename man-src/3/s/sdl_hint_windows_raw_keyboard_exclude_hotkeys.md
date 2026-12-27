---
title: "SDL_HINT_WINDOWS_RAW_KEYBOARD_EXCLUDE_HOTKEYS(3)"
name: "sdl_hint_windows_raw_keyboard_exclude_hotkeys"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_windows_raw_keyboard_exclude_hotkeys/"
description: "SDL_HINT_WINDOWS_RAW_KEYBOARD_EXCLUDE_HOTKEYS – A variable controlling whether or not the RIDEV_NOHOTKEYS flag is set when enabling Windows raw keyboard events."
---

<p>SDL_HINT_WINDOWS_RAW_KEYBOARD_EXCLUDE_HOTKEYS – A variable controlling whether or not the RIDEV_NOHOTKEYS flag is set when enabling Windows raw keyboard events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOWS_RAW_KEYBOARD_EXCLUDE_HOTKEYS "SDL_WINDOWS_RAW_KEYBOARD_EXCLUDE_HOTKEYS"</code></pre><h2>DESCRIPTION</h2>
<p>This blocks any hotkeys that have been registered by applications from having any effect beyond generating raw WM_INPUT events.</p>
<p>This flag does not affect system-hotkeys like ALT-TAB or CTRL-ALT-DEL, but does affect the Windows Logo key since it is a userland hotkey registered by explorer.exe.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Hotkeys are not excluded. (default)</p>
<p>• &quot;1&quot;: Hotkeys are excluded.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
