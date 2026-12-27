---
title: "SDL_HINT_NO_SIGNAL_HANDLERS(3)"
name: "sdl_hint_no_signal_handlers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_no_signal_handlers/"
description: "SDL_HINT_NO_SIGNAL_HANDLERS – Tell SDL not to catch the SIGINT or SIGTERM signals on POSIX platforms."
---

<p>SDL_HINT_NO_SIGNAL_HANDLERS – Tell SDL not to catch the SIGINT or SIGTERM signals on POSIX platforms.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_NO_SIGNAL_HANDLERS "SDL_NO_SIGNAL_HANDLERS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: SDL will install a SIGINT and SIGTERM handler, and when it catches a signal, convert it into an <b>SDL_EVENT_QUIT</b> event. (default)</p>
<p>• &quot;1&quot;: SDL will not install a signal handler at all.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
