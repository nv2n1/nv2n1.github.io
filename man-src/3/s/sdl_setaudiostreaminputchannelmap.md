---
title: "SDL_SetAudioStreamInputChannelMap(3)"
name: "sdl_setaudiostreaminputchannelmap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setaudiostreaminputchannelmap/"
description: "SDL_SetAudioStreamInputChannelMap – Set the current input channel map of an audio stream."
---

<p>SDL_SetAudioStreamInputChannelMap – Set the current input channel map of an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_SetAudioStreamInputChannelMap(SDL_AudioStream *stream, const int *chmap, int count);</code></pre><h2>DESCRIPTION</h2>
<p>Channel maps are optional; most things do not need them, instead passing data in the [order that SDL expects](CategoryAudio#channel-layouts).</p>
<p>The input channel map reorders data that is added to a stream via <b>SDL_PutAudioStreamData</b>. Future calls to <b>SDL_PutAudioStreamData</b> must provide data in the new channel order.</p>
<p>Each item in the array represents an input channel, and its value is the channel that it should be remapped to. To reverse a stereo signal's left and right values, you'd have an array of <b>{ 1, 0 }</b>. It is legal to remap multiple channels to the same thing, so <b>{ 1, 1 }</b> would duplicate the right channel to both channels of a stereo signal. An element in the channel map set to -1 instead of a valid channel will mute that channel, setting it to a silence value.</p>
<p>You cannot change the number of channels through a channel map, just reorder/mute them.</p>
<p>Data that was previously queued in the stream will still be operated on in the order that was current when it was added, which is to say you can put the end of a sound file in one order to a stream, change orders for the next sound file, and start putting that new data while the previous sound file is still queued, and everything will still play back correctly.</p>
<p>Audio streams default to no remapping applied. Passing a NULL channel map is legal, and turns off remapping.</p>
<p>SDL will copy the channel map; the caller does not have to save this array after this call.</p>
<p>If <b>count</b> is not equal to the current number of channels in the audio stream's format, this will fail. This is a safety measure to make sure a race condition hasn't changed the format while this call is setting the channel map.</p>
<p>Unlike attempting to change the stream's format, the input channel map on a stream bound to a recording device is permitted to change at any time; any data added to the stream from the device after this call will have the new mapping, but previously-added data will still have the prior mapping.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the <b>SDL_AudioStream</b> to change.</dd> 
<dt><i>chmap</i></dt> 
<dd>the new channel map, NULL to reset to default.</dd> 
<dt><i>count</i></dt> 
<dd>The number of channels in the map.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, as it holds a stream-specific mutex while running. Don't change the stream's format to have a different number of channels from a different thread at the same time, though!</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAudioStreamOutputChannelMap</b>(3)</p>
