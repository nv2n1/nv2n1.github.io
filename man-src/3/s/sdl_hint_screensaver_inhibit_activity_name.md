---
title: "SDL_HINT_SCREENSAVER_INHIBIT_ACTIVITY_NAME(3)"
name: "sdl_hint_screensaver_inhibit_activity_name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_screensaver_inhibit_activity_name/"
description: "SDL_HINT_SCREENSAVER_INHIBIT_ACTIVITY_NAME – Specify an \"activity name\" for screensaver inhibition."
---

<p>SDL_HINT_SCREENSAVER_INHIBIT_ACTIVITY_NAME – Specify an &quot;activity name&quot; for screensaver inhibition.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_SCREENSAVER_INHIBIT_ACTIVITY_NAME "SDL_SCREENSAVER_INHIBIT_ACTIVITY_NAME"</code></pre><h2>DESCRIPTION</h2>
<p>Some platforms, notably Linux desktops, list the applications which are inhibiting the screensaver or other power-saving features.</p>
<p>This hint lets you specify the &quot;activity name&quot; sent to the OS when <b>SDL_DisableScreenSaver</b>() is used (or the screensaver is automatically disabled). The contents of this hint are used when the screensaver is disabled. You should use a string that describes what your program is doing (and, therefore, why the screensaver is disabled). For example, &quot;Playing a game&quot; or &quot;Watching a video&quot;.</p>
<p>Setting this to &quot;&quot; or leaving it unset will have SDL use a reasonable default: &quot;Playing a game&quot; or something similar.</p>
<p>This hint should be set before calling <b>SDL_DisableScreenSaver</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
