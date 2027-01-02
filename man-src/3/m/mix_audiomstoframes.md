---
title: "MIX_AudioMSToFrames(3)"
name: "mix_audiomstoframes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_audiomstoframes/"
description: "MIX_AudioMSToFrames – Convert milliseconds to sample frames for a MIX_Audio's format."
---

<p>MIX_AudioMSToFrames – Convert milliseconds to sample frames for a <b>MIX_Audio</b>'s format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
Sint64 MIX_AudioMSToFrames(MIX_Audio *audio, Sint64 ms);</code></pre><h2>DESCRIPTION</h2>
<p>This calculates time based on the audio's initial format, even if the format would change mid-stream.</p>
<p>If <b>ms</b> is &lt; 0, this returns -1.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>audio</i></dt> 
<dd>the audio to query.</dd> 
<dt><i>ms</i></dt> 
<dd>the milliseconds to convert to audio-specific sample frames.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns Converted number of sample frames, or -1 for errors/no input; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_AudioFramesToMS</b>(3)</p>
