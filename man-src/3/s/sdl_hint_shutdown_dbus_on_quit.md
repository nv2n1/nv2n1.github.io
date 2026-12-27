---
title: "SDL_HINT_SHUTDOWN_DBUS_ON_QUIT(3)"
name: "sdl_hint_shutdown_dbus_on_quit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_shutdown_dbus_on_quit/"
description: "SDL_HINT_SHUTDOWN_DBUS_ON_QUIT – A variable controlling whether SDL calls dbus_shutdown() on quit."
---

<p>SDL_HINT_SHUTDOWN_DBUS_ON_QUIT – A variable controlling whether SDL calls dbus_shutdown() on quit.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_SHUTDOWN_DBUS_ON_QUIT "SDL_SHUTDOWN_DBUS_ON_QUIT"</code></pre><h2>DESCRIPTION</h2>
<p>This is useful as a debug tool to validate memory leaks, but shouldn't ever be set in production applications, as other libraries used by the application might use dbus under the hood and this can cause crashes if they continue after <b>SDL_Quit</b>().</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: SDL will not call dbus_shutdown() on quit. (default)</p>
<p>• &quot;1&quot;: SDL will call dbus_shutdown() on quit.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
