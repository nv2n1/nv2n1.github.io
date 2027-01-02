---
title: "MIX_SetTrackOutputChannelMap(3)"
name: "mix_settrackoutputchannelmap"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrackoutputchannelmap/"
description: "MIX_SetTrackOutputChannelMap – Set the current output channel map of a track."
---

<p>MIX_SetTrackOutputChannelMap – Set the current output channel map of a track.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrackOutputChannelMap(MIX_Track *track, const int *chmap, int count);</code></pre><h2>DESCRIPTION</h2>
<p>Channel maps are optional; most things do not need them, instead passing data in the order that SDL expects.</p>
<p>The output channel map reorders track data after transformations and before it is mixed into a mixer group. This can be useful for reversing stereo channels, for example.</p>
<p>Each item in the array represents an input channel, and its value is the channel that it should be remapped to. To reverse a stereo signal's left and right values, you'd have an array of <b>{ 1, 0 }</b>. It is legal to remap multiple channels to the same thing, so <b>{ 1, 1 }</b> would duplicate the right channel to both channels of a stereo signal. An element in the channel map set to -1 instead of a valid channel will mute that channel, setting it to a silence value.</p>
<p>You cannot change the number of channels through a channel map, just reorder/mute them.</p>
<p>Tracks default to no remapping applied. Passing a NULL channel map is legal, and turns off remapping.</p>
<p>SDL_mixer will copy the channel map; the caller does not have to save this array after this call.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to change.</dd> 
<dt><i>chmap</i></dt> 
<dd>the new channel map, NULL to reset to default.</dd> 
<dt><i>count</i></dt> 
<dd>The number of channels in the map.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
