---
title: "SDL_HINT_X11_WINDOW_TYPE(3)"
name: "sdl_hint_x11_window_type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_x11_window_type/"
description: "SDL_HINT_X11_WINDOW_TYPE – A variable specifying the type of an X11 window."
---

<p>SDL_HINT_X11_WINDOW_TYPE – A variable specifying the type of an X11 window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_X11_WINDOW_TYPE "SDL_X11_WINDOW_TYPE"</code></pre><h2>DESCRIPTION</h2>
<p>During <b>SDL_CreateWindow</b>, SDL uses the _NET_WM_WINDOW_TYPE X11 property to report to the window manager the type of window it wants to create. This might be set to various things if <b>SDL_WINDOW_TOOLTIP</b> or <b>SDL_WINDOW_POPUP_MENU</b>, etc, were specified. For &quot;normal&quot; windows that haven't set a specific type, this hint can be used to specify a custom type. For example, a dock window might set this to &quot;_NET_WM_WINDOW_TYPE_DOCK&quot;.</p>
<p>This hint should be set before creating a window.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
