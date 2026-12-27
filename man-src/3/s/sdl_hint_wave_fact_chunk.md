---
title: "SDL_HINT_WAVE_FACT_CHUNK(3)"
name: "sdl_hint_wave_fact_chunk"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_wave_fact_chunk/"
description: "SDL_HINT_WAVE_FACT_CHUNK – A variable controlling how the fact chunk affects the loading of a WAVE file."
---

<p>SDL_HINT_WAVE_FACT_CHUNK – A variable controlling how the fact chunk affects the loading of a WAVE file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WAVE_FACT_CHUNK "SDL_WAVE_FACT_CHUNK"</code></pre><h2>DESCRIPTION</h2>
<p>The fact chunk stores information about the number of samples of a WAVE file. The Standards Update from Microsoft notes that this value can be used to 'determine the length of the data in seconds'. This is especially useful for compressed formats (for which this is a mandatory chunk) if they produce multiple sample frames per block and truncating the block is not allowed. The fact chunk can exactly specify how many sample frames there should be in this case.</p>
<p>Unfortunately, most application seem to ignore the fact chunk and so SDL ignores it by default as well.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;truncate&quot; - Use the number of samples to truncate the wave data if the fact chunk is present and valid.</p>
<p>• &quot;strict&quot; - Like &quot;truncate&quot;, but raise an error if the fact chunk is invalid, not present for non-PCM formats, or if the data chunk doesn't have that many samples.</p>
<p>• &quot;ignorezero&quot; - Like &quot;truncate&quot;, but ignore fact chunk if the number of samples is zero.</p>
<p>• &quot;ignore&quot; - Ignore fact chunk entirely. (default)</p>
<p>This hint should be set before calling <b>SDL_LoadWAV</b>() or <b>SDL_LoadWAV_IO</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
