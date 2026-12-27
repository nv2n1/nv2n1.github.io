---
title: "SDL_HINT_POLL_SENTINEL(3)"
name: "sdl_hint_poll_sentinel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_poll_sentinel/"
description: "SDL_HINT_POLL_SENTINEL – A variable controlling the use of a sentinel event when polling the event queue."
---

<p>SDL_HINT_POLL_SENTINEL – A variable controlling the use of a sentinel event when polling the event queue.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_POLL_SENTINEL "SDL_POLL_SENTINEL"</code></pre><h2>DESCRIPTION</h2>
<p>When polling for events, <b>SDL_PumpEvents</b> is used to gather new events from devices. If a device keeps producing new events between calls to <b>SDL_PumpEvents</b>, a poll loop will become stuck until the new events stop. This is most noticeable when moving a high frequency mouse.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable poll sentinels.</p>
<p>• &quot;1&quot;: Enable poll sentinels. (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
