---
title: "SDL_HINT_EVENT_LOGGING(3)"
name: "sdl_hint_event_logging"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_event_logging/"
description: "SDL_HINT_EVENT_LOGGING – A variable controlling verbosity of the logging of SDL events pushed onto the internal queue."
---

<p>SDL_HINT_EVENT_LOGGING – A variable controlling verbosity of the logging of SDL events pushed onto the internal queue.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_EVENT_LOGGING "SDL_EVENT_LOGGING"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values, from least to most verbose:</p>
<p>• &quot;0&quot;: Don't log any events. (default)</p>
<p>• &quot;1&quot;: Log most events (other than the really spammy ones).</p>
<p>• &quot;2&quot;: Include mouse and finger motion events.</p>
<p>This is generally meant to be used to debug SDL itself, but can be useful for application developers that need better visibility into what is going on in the event queue. Logged events are sent through <b>SDL_Log</b>(), which means by default they appear on stdout on most platforms or maybe OutputDebugString() on Windows, and can be funneled by the app with <b>SDL_SetLogOutputFunction</b>(), etc.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
