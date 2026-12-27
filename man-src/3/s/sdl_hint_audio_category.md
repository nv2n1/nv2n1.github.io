---
title: "SDL_HINT_AUDIO_CATEGORY(3)"
name: "sdl_hint_audio_category"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_category/"
description: "SDL_HINT_AUDIO_CATEGORY – A variable controlling the audio category on iOS and macOS."
---

<p>SDL_HINT_AUDIO_CATEGORY – A variable controlling the audio category on iOS and macOS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_CATEGORY "SDL_AUDIO_CATEGORY"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;ambient&quot;: Use the AVAudioSessionCategoryAmbient audio category, will be muted by the phone mute switch (default)</p>
<p>• &quot;playback&quot;: Use the AVAudioSessionCategoryPlayback category.</p>
<p>For more information, see Apple's documentation: https://developer.apple.com/library/content/documentation/Audio/Conceptual/AudioSessionProgrammingGuide/AudioSessionCategoriesandModes/AudioSessionCategoriesandModes.html</p>
<p>This hint should be set before an audio device is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
