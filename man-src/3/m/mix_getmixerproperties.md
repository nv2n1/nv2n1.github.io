---
title: "MIX_GetMixerProperties(3)"
name: "mix_getmixerproperties"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_getmixerproperties/"
description: "MIX_GetMixerProperties – Get the properties associated with a mixer."
---

<p>MIX_GetMixerProperties – Get the properties associated with a mixer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
SDL_PropertiesID MIX_GetMixerProperties(MIX_Mixer *mixer);</code></pre><h2>DESCRIPTION</h2>
<p>The following read-only properties are provided by SDL_mixer:</p>
<p>• <b>MIX_PROP_MIXER_DEVICE_NUMBER</b>: the SDL_AudioDeviceID that this mixer has opened for playback. This will be zero (no device) if the mixer was created with Mix_CreateMixer() instead of Mix_CreateMixerDevice().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
