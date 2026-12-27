---
title: "SDL_HINT_ANDROID_LOW_LATENCY_AUDIO(3)"
name: "sdl_hint_android_low_latency_audio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_android_low_latency_audio/"
description: "SDL_HINT_ANDROID_LOW_LATENCY_AUDIO – A variable to control whether low latency audio should be enabled."
---

<p>SDL_HINT_ANDROID_LOW_LATENCY_AUDIO – A variable to control whether low latency audio should be enabled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_ANDROID_LOW_LATENCY_AUDIO "SDL_ANDROID_LOW_LATENCY_AUDIO"</code></pre><h2>DESCRIPTION</h2>
<p>Some devices have poor quality output when this is enabled, but this is usually an improvement in audio latency.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Low latency audio is not enabled.</p>
<p>• &quot;1&quot;: Low latency audio is enabled. (default)</p>
<p>This hint should be set before SDL audio is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
