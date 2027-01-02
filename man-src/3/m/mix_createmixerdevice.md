---
title: "MIX_CreateMixerDevice(3)"
name: "mix_createmixerdevice"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_createmixerdevice/"
description: "MIX_CreateMixerDevice – Create a mixer that plays sound directly to an audio device."
---

<p>MIX_CreateMixerDevice – Create a mixer that plays sound directly to an audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Mixer * MIX_CreateMixerDevice(SDL_AudioDeviceID devid, const SDL_AudioSpec *spec);</code></pre><h2>DESCRIPTION</h2>
<p>This is usually the function you want, vs <b>MIX_CreateMixer</b>().</p>
<p>You can choose a specific device ID to open, following SDL's usual rules, but often the correct choice is to specify SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK and let SDL figure out what device to use (and seamlessly transition you to new hardware if the default changes).</p>
<p>Only playback devices make sense here. Attempting to open a recording device will fail.</p>
<p>This will call SDL_Init(SDL_INIT_AUDIO) internally; it's safe to call SDL_Init() before this call, too, if you intend to enumerate audio devices to choose one to open here.</p>
<p>An audio format can be requested, and the system will try to set the hardware to those specifications, or as close as possible, but this is just a hint. SDL_mixer will handle all data conversion behind the scenes in any case, and specifying a NULL spec is a reasonable choice. The best reason to specify a format is because you know all your data is in that format and it might save some unnecessary CPU time on conversion.</p>
<p>The actual device format chosen is available through <b>MIX_GetMixerFormat</b>().</p>
<p>Once a mixer is created, next steps are usually to load audio (through <b>MIX_LoadAudio</b>() and friends), create a track <b></b>(<b>MIX_CreateTrack</b>()), and play that audio through that track.</p>
<p>When done with the mixer, it can be destroyed with <b>MIX_DestroyMixer</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>the device to open for playback, or SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK for the default.</dd> 
<dt><i>spec</i></dt> 
<dd>the audio format to request from the device. May be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a mixer that can be used to play audio, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_CreateMixer</b>(3), <b>MIX_DestroyMixer</b>(3)</p>
