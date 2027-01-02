---
title: "MIX_PlayTag(3)"
name: "mix_playtag"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_playtag/"
description: "MIX_PlayTag – Start (or restart) mixing all tracks with a specific tag for playback."
---

<p>MIX_PlayTag – Start (or restart) mixing all tracks with a specific tag for playback.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_PlayTag(MIX_Mixer *mixer, const char *tag, SDL_PropertiesID options);</code></pre><h2>DESCRIPTION</h2>
<p>This function follows all the same rules as <b>MIX_PlayTrack</b>(); please refer to its documentation for the details. Unlike that function, <b>MIX_PlayTag</b>() operates on multiple tracks at once that have the specified tag applied, via <b>MIX_TagTrack</b>().</p>
<p>If all of your tagged tracks have different sample rates, it would make sense to use the <b>*_MILLISECONDS_NUMBER</b> properties in your <b>options</b>, instead of <b>*_FRAMES_NUMBER</b>, and let SDL_mixer figure out how to apply it to each track.</p>
<p>This function returns true if all tagged tracks are started (or restarted). If any track fails, this function returns false, but all tracks that could start will still be started even when this function reports failure.</p>
<p>From the point of view of the mixing process, all tracks that successfully (re)start will do so at the exact same moment.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer on which to look for tagged tracks.</dd> 
<dt><i>tag</i></dt> 
<dd>the tag to use when searching for tracks.</dd> 
<dt><i>options</i></dt> 
<dd>the set of options that will be applied to each track.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_PlayTrack</b>(3), <b>MIX_TagTrack</b>(3), <b>MIX_StopTrack</b>(3), <b>MIX_PauseTrack</b>(3), <b>MIX_TrackPlaying</b>(3)</p>
