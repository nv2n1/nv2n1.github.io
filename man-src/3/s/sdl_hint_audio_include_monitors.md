---
title: "SDL_HINT_AUDIO_INCLUDE_MONITORS(3)"
name: "sdl_hint_audio_include_monitors"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_include_monitors/"
description: "SDL_HINT_AUDIO_INCLUDE_MONITORS – A variable that causes SDL to not ignore audio \"monitors\"."
---

<p>SDL_HINT_AUDIO_INCLUDE_MONITORS – A variable that causes SDL to not ignore audio &quot;monitors&quot;.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_INCLUDE_MONITORS "SDL_AUDIO_INCLUDE_MONITORS"</code></pre><h2>DESCRIPTION</h2>
<p>This is currently only used by the PulseAudio driver.</p>
<p>By default, SDL ignores audio devices that aren't associated with physical hardware. Changing this hint to &quot;1&quot; will expose anything SDL sees that appears to be an audio source or sink. This will add &quot;devices&quot; to the list that the user probably doesn't want or need, but it can be useful in scenarios where you want to hook up SDL to some sort of virtual device, etc.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Audio monitor devices will be ignored. (default)</p>
<p>• &quot;1&quot;: Audio monitor devices will show up in the device list.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
