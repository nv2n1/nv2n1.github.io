---
title: "SDL_HINT_TIMER_RESOLUTION(3)"
name: "sdl_hint_timer_resolution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_timer_resolution/"
description: "SDL_HINT_TIMER_RESOLUTION – A variable that controls the timer resolution, in milliseconds."
---

<p>SDL_HINT_TIMER_RESOLUTION – A variable that controls the timer resolution, in milliseconds.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_TIMER_RESOLUTION "SDL_TIMER_RESOLUTION"</code></pre><h2>DESCRIPTION</h2>
<p>The higher resolution the timer, the more frequently the CPU services timer interrupts, and the more precise delays are, but this takes up power and CPU time. This hint is only used on Windows.</p>
<p>See this blog post for more information: http://randomascii.wordpress.com/2013/07/08/windows-timer-resolution-megawatts-wasted/</p>
<p>The default value is &quot;1&quot;.</p>
<p>If this variable is set to &quot;0&quot;, the system timer resolution is not set.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
