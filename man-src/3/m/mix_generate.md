---
title: "MIX_Generate(3)"
name: "mix_generate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_generate/"
description: "MIX_Generate – Generate mixer output when not driving an audio device."
---

<p>MIX_Generate – Generate mixer output when not driving an audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
int MIX_Generate(MIX_Mixer *mixer, void *buffer, int buflen);</code></pre><h2>DESCRIPTION</h2>
<p>SDL_mixer allows the creation of <b>MIX_Mixer</b> objects that are not connected to an audio device, by calling <b>MIX_CreateMixer</b>() instead of <b>MIX_CreateMixerDevice</b>(). Such mixers will not generate output until explicitly requested through this function.</p>
<p>The caller may request as much audio as desired, so long as <b>buflen</b> is a multiple of the sample frame size specified when creating the mixer (for example, if requesting stereo Sint16 audio, buflen must be a multiple of 4: 2 bytes-per-channel times 2 channels).</p>
<p>The mixer will mix as quickly as possible; since it works in sample frames instead of time, it can potentially generate enormous amounts of audio in a small amount of time.</p>
<p>On success, this always fills <b>buffer</b> with <b>buflen</b> bytes of audio; if all playing tracks finish mixing, it will fill the remaining buffer with silence.</p>
<p>Each call to this function will pick up where it left off, playing tracks will continue to mix from the point the previous call completed, etc. The mixer state can be changed between each call in any way desired: tracks can be added, played, stopped, changed, removed, etc. Effectively this function does the same thing SDL_mixer does internally when the audio device needs more audio to play.</p>
<p>This function can not be used with mixers from <b>MIX_CreateMixerDevice</b>(); those generate audio as needed internally.</p>
<p>This function returns the number of _bytes_ of real audio mixed, which might be less than <b>buflen</b>. While all <b>buflen</b> bytes of <b>buffer</b> will be initialized, if available tracks to mix run out, the end of the buffer will be initialized with silence; this silence will not be counted in the return value, so the caller has the option to identify how much of the buffer has legimitate contents vs appended silence. As such, any value &gt;= 0 signifies success. A return value of -1 means failure (out of memory, invalid parameters, etc).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer for which to generate more audio.</dd> 
<dt><i>buffer</i></dt> 
<dd>a pointer to a buffer to store audio in.</dd> 
<dt><i>buflen</i></dt> 
<dd>the number of bytes to store in buffer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns The number of bytes of mixed audio, discounting appended silence, on success, or -1 on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_CreateMixer</b>(3)</p>
