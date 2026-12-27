---
title: "SDL_HINT_QUIT_ON_LAST_WINDOW_CLOSE(3)"
name: "sdl_hint_quit_on_last_window_close"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_quit_on_last_window_close/"
description: "SDL_HINT_QUIT_ON_LAST_WINDOW_CLOSE – A variable that decides whether to send SDL_EVENT_QUIT when closing the last window."
---

<p>SDL_HINT_QUIT_ON_LAST_WINDOW_CLOSE – A variable that decides whether to send <b>SDL_EVENT_QUIT</b> when closing the last window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_QUIT_ON_LAST_WINDOW_CLOSE "SDL_QUIT_ON_LAST_WINDOW_CLOSE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: SDL will not send an <b>SDL_EVENT_QUIT</b> event when the last window is requesting to close. Note that in this case, there are still other legitimate reasons one might get an <b>SDL_EVENT_QUIT</b> event: choosing &quot;Quit&quot; from the macOS menu bar, sending a SIGINT (ctrl-c) on Unix, etc.</p>
<p>• &quot;1&quot;: SDL will send a quit event when the last window is requesting to close. (default)</p>
<p>If there is at least one active system tray icon, <b>SDL_EVENT_QUIT</b> will instead be sent when both the last window will be closed and the last tray icon will be destroyed.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
