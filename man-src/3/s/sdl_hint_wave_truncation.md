---
title: "SDL_HINT_WAVE_TRUNCATION(3)"
name: "sdl_hint_wave_truncation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_wave_truncation/"
description: "SDL_HINT_WAVE_TRUNCATION – A variable controlling how a truncated WAVE file is handled."
---

<p>SDL_HINT_WAVE_TRUNCATION – A variable controlling how a truncated WAVE file is handled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WAVE_TRUNCATION "SDL_WAVE_TRUNCATION"</code></pre><h2>DESCRIPTION</h2>
<p>A WAVE file is considered truncated if any of the chunks are incomplete or the data chunk size is not a multiple of the block size. By default, SDL decodes until the first incomplete block, as most applications seem to do.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;verystrict&quot; - Raise an error if the file is truncated.</p>
<p>• &quot;strict&quot; - Like &quot;verystrict&quot;, but the size of the RIFF chunk is ignored.</p>
<p>• &quot;dropframe&quot; - Decode until the first incomplete sample frame.</p>
<p>• &quot;dropblock&quot; - Decode until the first incomplete block. (default)</p>
<p>This hint should be set before calling <b>SDL_LoadWAV</b>() or <b>SDL_LoadWAV_IO</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
