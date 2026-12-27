---
title: "SDL_Condition(3)"
name: "sdl_condition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_condition/"
description: "SDL_Condition – A means to block multiple threads until a condition is satisfied."
---

<p>SDL_Condition – A means to block multiple threads until a condition is satisfied.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
typedef struct SDL_Condition SDL_Condition;</code></pre><h2>DESCRIPTION</h2>
<p>Condition variables, paired with an <b>SDL_Mutex</b>, let an app halt multiple threads until a condition has occurred, at which time the app can release one or all waiting threads.</p>
<p>Wikipedia has a thorough explanation of the concept:</p>
<p>https://en.wikipedia.org/wiki/Condition_variable</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
