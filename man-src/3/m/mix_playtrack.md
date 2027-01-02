---
title: "MIX_PlayTrack(3)"
name: "mix_playtrack"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_playtrack/"
description: "MIX_PlayTrack – Start (or restart) mixing a track for playback."
---

<p>MIX_PlayTrack – Start (or restart) mixing a track for playback.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_PlayTrack(MIX_Track *track, SDL_PropertiesID options);</code></pre><h2>DESCRIPTION</h2>
<p>The track will use whatever input was last assigned to it when playing; an input must be assigned to this track or this function will fail. Inputs are assigned with calls to <b>MIX_SetTrackAudio</b>(), <b>MIX_SetTrackAudioStream</b>(), or <b>MIX_SetTrackIOStream</b>().</p>
<p>If the track is already playing, or paused, this will restart the track with the newly-specified parameters.</p>
<p>As there are several parameters, and more may be added in the future, they are specified with an SDL_PropertiesID. The parameters have reasonable defaults, and specifying a 0 for <b>options</b> will choose defaults for everything.</p>
<p>SDL_PropertiesID are discussed in <br/> ⟨URL: ⟩ <br/> .</p>
<p>These are the supported properties:</p>
<p>• <b>MIX_PROP_PLAY_LOOPS_NUMBER</b>: The number of times to loop the track when it reaches the end. A value of 1 will loop to the start one time. Zero will not loop at all. A value of -1 requests infinite loops. If the input is not seekable and this value isn't zero, this function will report success but the track will stop at the point it should loop. Default 0.</p>
<p>• <b>MIX_PROP_PLAY_MAX_FRAME_NUMBER</b>: Mix at most to this sample frame position in the track. This will be treated as if the input reach EOF at this point in the audio file. If -1, mix all available audio without a limit. Default -1.</p>
<p>• <b>MIX_PROP_PLAY_MAX_MILLISECONDS_NUMBER</b>: The same as using the <b>MIX_PROP_PLAY_MAX_FRAME_NUMBER</b> property, but the value is specified in milliseconds instead of sample frames. If both properties are specified, the sample frames value is favored. Default -1.</p>
<p>• <b>MIX_PROP_PLAY_START_FRAME_NUMBER</b>: Start mixing from this sample frame position in the track's input. A value &lt;= 0 will begin from the start of the track's input. If the input is not seekable and this value is &gt; 0, this function will report failure. Default 0.</p>
<p>• <b>MIX_PROP_PLAY_START_MILLISECOND_NUMBER</b>: The same as using the <b>MIX_PROP_PLAY_START_FRAME_NUMBER</b> property, but the value is specified in milliseconds instead of sample frames. If both properties are specified, the sample frames value is favored. Default 0.</p>
<p>• <b>MIX_PROP_PLAY_LOOP_START_FRAME_NUMBER</b>: If the track is looping, this is the sample frame position that the track will loop back to; this lets one play an intro at the start of a track on the first iteration, but have a loop point somewhere in the middle thereafter. A value &lt;= 0 will begin the loop from the start of the track's input. Default 0.</p>
<p>• <b>MIX_PROP_PLAY_LOOP_START_MILLISECOND_NUMBER</b>: The same as using the <b>MIX_PROP_PLAY_LOOP_START_FRAME_NUMBER</b> property, but the value is specified in milliseconds instead of sample frames. If both properties are specified, the sample frames value is favored. Default 0.</p>
<p>• <b>MIX_PROP_PLAY_FADE_IN_FRAMES_NUMBER</b>: The number of sample frames over which to fade in the newly-started track. The track will begin mixing silence and reach full volume smoothly over this many sample frames. If the track loops before the fade-in is complete, it will continue to fade correctly from the loop point. A value &lt;= 0 will disable fade-in, so the track starts mixing at full volume. Default 0.</p>
<p>• <b>MIX_PROP_PLAY_FADE_IN_MILLISECONDS_NUMBER</b>: The same as using the <b>MIX_PROP_PLAY_FADE_IN_FRAMES_NUMBER</b> property, but the value is specified in milliseconds instead of sample frames. If both properties are specified, the sample frames value is favored. Default 0.</p>
<p>• <b>MIX_PROP_PLAY_FADE_IN_START_GAIN_FLOAT</b>: If fading in, start fading from this volume level. 0.0f is silence and 1.0f is full volume, every in between is a linear change in gain. The specified value will be clamped between 0.0f and 1.0f. Default 0.0f.</p>
<p>• <b>MIX_PROP_PLAY_APPEND_SILENCE_FRAMES_NUMBER</b>: At the end of mixing this track, after all loops are complete, append this many sample frames of silence as if it were part of the audio file. This allows for apps to implement effects in callbacks, like reverb, that need to generate samples past the end of the stream's audio, or perhaps introduce a delay before starting a new sound on the track without having to manage it directly. A value &lt;= 0 generates no silence before stopping the track. Default 0.</p>
<p>• <b>MIX_PROP_PLAY_APPEND_SILENCE_MILLISECONDS_NUMBER</b>: The same as using the <b>MIX_PROP_PLAY_APPEND_SILENCE_FRAMES_NUMBER</b> property, but the value is specified in milliseconds instead of sample frames. If both properties are specified, the sample frames value is favored. Default 0.</p>
<p>• <b>MIX_PROP_PLAY_HALT_WHEN_EXHAUSTED_BOOLEAN</b>: If true, when input is completely consumed for the track, the mixer will mark the track as stopped (and call any appropriate <b>MIX_TrackStoppedCallback</b>, etc); to play more, the track will need to be restarted. If false, the track will just not contribute to the mix, but it will not be marked as stopped. There may be clever logic tricks this exposes generally, but this property is specifically useful when the track's input is an SDL_AudioStream assigned via <b>MIX_SetTrackAudioStream</b>(). Setting this property to true can be useful when pushing a complete piece of audio to the stream that has a definite ending, as the track will operate like any other audio was applied. Setting to false means as new data is added to the stream, the mixer will start using it as soon as possible, which is useful when audio should play immediately as it drips in: new VoIP packets, etc. Note that in this situation, if the audio runs out when needed, there _will_ be gaps in the mixed output, so try to buffer enough data to avoid this when possible. Note that a track is not consider exhausted until all its loops and appended silence have been mixed (and also, that loops don't mean anything when the input is an AudioStream). Default true.</p>
<p>• <b>MIX_PROP_PLAY_START_ORDER_NUMBER</b>: This is a special-case property that most apps can ignore. For mod file formats, start mixing from a specific &quot;order&quot; index instead of the start of the file. A value &lt; 0 will cause this property to be ignored. If the decoder doesn't support this property, it will also be ignored. If this property is _not_ ignored, the <b>MIX_PROP_PLAY_START_FRAME_NUMBER</b> and <b>MIX_PROP_PLAY_START_MILLISECOND_NUMBER</b> properties will be ignored instead. Default -1. Since SDL_mixer 3.2.2.</p>
<p>If this function fails, mixing of this track will not start (or restart, if it was already started).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to start (or restart) mixing.</dd> 
<dt><i>options</i></dt> 
<dd>a set of properties that control playback. May be zero.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_PlayTag</b>(3), <b>MIX_PlayAudio</b>(3), <b>MIX_StopTrack</b>(3), <b>MIX_PauseTrack</b>(3), <b>MIX_TrackPlaying</b>(3)</p>
