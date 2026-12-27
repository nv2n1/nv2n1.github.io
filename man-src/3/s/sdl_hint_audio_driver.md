---
title: "SDL_HINT_AUDIO_DRIVER(3)"
name: "sdl_hint_audio_driver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_driver/"
description: "SDL_HINT_AUDIO_DRIVER – A variable that specifies an audio backend to use."
---

<p>SDL_HINT_AUDIO_DRIVER – A variable that specifies an audio backend to use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_DRIVER "SDL_AUDIO_DRIVER"</code></pre><h2>DESCRIPTION</h2>
<p>By default, SDL will try all available audio backends in a reasonable order until it finds one that can work, but this hint allows the app or user to force a specific driver, such as &quot;pipewire&quot; if, say, you are on PulseAudio but want to try talking to the lower level instead.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
