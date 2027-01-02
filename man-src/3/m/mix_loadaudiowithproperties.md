---
title: "MIX_LoadAudioWithProperties(3)"
name: "mix_loadaudiowithproperties"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_loadaudiowithproperties/"
description: "MIX_LoadAudioWithProperties – Load audio for playback through a collection of properties."
---

<p>MIX_LoadAudioWithProperties – Load audio for playback through a collection of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Audio * MIX_LoadAudioWithProperties(SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>Please see <b>MIX_LoadAudio_IO</b>() for a description of what the various LoadAudio functions do. This function uses properties to dictate how it operates, and exposes functionality the other functions don't provide.</p>
<p>SDL_PropertiesID are discussed in <br/> ⟨URL: ⟩ <br/> . These are the supported properties:</p>
<p>• <b>MIX_PROP_AUDIO_LOAD_IOSTREAM_POINTER</b>: a pointer to an SDL_IOStream to be used to load audio data. Required. This stream must be able to seek!</p>
<p>• <b>MIX_PROP_AUDIO_LOAD_CLOSEIO_BOOLEAN</b>: true if SDL_mixer should close the SDL_IOStream before returning (success or failure).</p>
<p>• <b>MIX_PROP_AUDIO_LOAD_PREDECODE_BOOLEAN</b>: true if SDL_mixer should fully decode and decompress the data before returning. Otherwise it will be stored in its original state and decompressed on demand.</p>
<p>• <b>MIX_PROP_AUDIO_LOAD_PREFERRED_MIXER_POINTER</b>: a pointer to a <b>MIX_Mixer</b>, in case steps can be made to match its format when decoding. Optional.</p>
<p>• <b>MIX_PROP_AUDIO_LOAD_SKIP_METADATA_TAGS_BOOLEAN</b>: true to skip parsing metadata tags, like ID3 and APE tags. This can be used to speed up loading _if the data definitely doesn't have these tags_. Some decoders will fail if these tags are present when this property is true.</p>
<p>• <b>MIX_PROP_AUDIO_LOAD_IGNORE_LOOPS_BOOLEAN</b>: true to ignore metadata in the audio data specifying loop points. This will make a file decode from start to finish without looping, even if the file specified it should have. This audio can still be looped at playback time via <b>MIX_Track</b> loop settings, regardless of this setting. Default false.</p>
<p>• <b>MIX_PROP_AUDIO_DECODER_STRING</b>: the name of the decoder to use for this data. Optional. If not specified, SDL_mixer will examine the data and choose the best decoder. These names are the same returned from <b>MIX_GetAudioDecoder</b>().</p>
<p>Specific decoders might accept additional custom properties, such as where to find soundfonts for MIDI playback, etc.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>a set of properties on how to load audio.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an audio object that can be used to make sound on a mixer, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_DestroyAudio</b>(3), <b>MIX_SetTrackAudio</b>(3), <b>MIX_LoadAudio</b>(3), <b>MIX_LoadAudio_IO</b>(3)</p>
