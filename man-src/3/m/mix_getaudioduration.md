---
title: "MIX_GetAudioDuration(3)"
name: "mix_getaudioduration"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_getaudioduration/"
description: "MIX_GetAudioDuration – Get the length of a MIX_Audio's playback in sample frames."
---

<p>MIX_GetAudioDuration – Get the length of a <b>MIX_Audio</b>'s playback in sample frames.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
Sint64 MIX_GetAudioDuration(MIX_Audio *audio);
#define MIX_DURATION_UNKNOWN -1
#define MIX_DURATION_INFINITE -2</code></pre><h2>DESCRIPTION</h2>
<p>This information is also available via the <b>MIX_PROP_METADATA_DURATION_FRAMES_NUMBER</b> property, but it's common enough to provide a simple accessor function.</p>
<p>This reports the length of the data in _sample frames_, so sample-perfect mixing can be possible. Sample frames are only meaningful as a measure of time if the sample rate (frequency) is also known. To convert from sample frames to milliseconds, use <b>MIX_AudioFramesToMS</b>().</p>
<p>Not all audio file formats can report the complete length of the data they will produce through decoding: some can't calculate it, some might produce infinite audio.</p>
<p>Also, some file formats can only report duration as a unit of time, which means SDL_mixer might have to estimate sample frames from that information. With less precision, the reported duration might be off by a few sample frames in either direction.</p>
<p>This will return a value &gt;= 0 if a duration is known. It might also return <b>MIX_DURATION_UNKNOWN</b> or <b>MIX_DURATION_INFINITE</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>audio</i></dt> 
<dd>the audio to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the length of the audio in sample frames, or <b>MIX_DURATION_UNKNOWN</b> or <b>MIX_DURATION_INFINITE</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
