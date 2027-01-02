---
title: "MIX_DestroyMixer(3)"
name: "mix_destroymixer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_destroymixer/"
description: "MIX_DestroyMixer – Free a mixer."
---

<p>MIX_DestroyMixer – Free a mixer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
void MIX_DestroyMixer(MIX_Mixer *mixer);</code></pre><h2>DESCRIPTION</h2>
<p>If this mixer was created with <b>MIX_CreateMixerDevice</b>(), this function will also close the audio device and call SDL_QuitSubSystem(SDL_INIT_AUDIO).</p>
<p>Any <b>MIX_Group</b> or <b>MIX_Track</b> created for this mixer will also be destroyed. Do not access them again or attempt to destroy them after the device is destroyed. <b>MIX_Audio</b> objects will not be destroyed, since they can be shared between mixers (but those will all be destroyed during <b>MIX_Quit</b>()).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>If this is used with a <b>MIX_Mixer</b> from <b>MIX_CreateMixerDevice</b>, then this function should only be called on the main thread. If this is used with a <b>MIX_Mixer</b> from <b>MIX_CreateMixer</b>, then it is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_CreateMixerDevice</b>(3), <b>MIX_CreateMixer</b>(3)</p>
