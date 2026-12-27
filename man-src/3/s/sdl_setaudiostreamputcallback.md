---
title: "SDL_SetAudioStreamPutCallback(3)"
name: "sdl_setaudiostreamputcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setaudiostreamputcallback/"
description: "SDL_SetAudioStreamPutCallback – Set a callback that runs when data is added to an audio stream."
---

<p>SDL_SetAudioStreamPutCallback – Set a callback that runs when data is added to an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_SetAudioStreamPutCallback(SDL_AudioStream *stream, SDL_AudioStreamCallback callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>This callback is called _after_ the data is added to the stream, giving the callback the chance to obtain it immediately.</p>
<p>The callback can (optionally) call <b>SDL_GetAudioStreamData</b>() to obtain audio from the stream during this call.</p>
<p>The callback's <b>additional_amount</b> argument is how many bytes of _converted_ data (in the stream's output format) was provided by the caller, although this may underestimate a little for safety. This value might be less than what is currently available in the stream, if data was already there, and might be less than the caller provided if the stream needs to keep a buffer to aid in resampling. Which means the callback may be provided with zero bytes, and a different amount on each call.</p>
<p>The callback may call <b>SDL_GetAudioStreamAvailable</b> to see the total amount currently available to read from the stream, instead of the total provided by the current call.</p>
<p>The callback is not required to obtain all data. It is allowed to read less or none at all. Anything not read now simply remains in the stream for later access.</p>
<p>Clearing or flushing an audio stream does not call this callback.</p>
<p>This function obtains the stream's lock, which means any existing callback (get or put) in progress will finish running before setting the new callback.</p>
<p>Setting a NULL function turns off the callback.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream to set the new callback on.</dd> 
<dt><i>callback</i></dt> 
<dd>the new callback function to call when data is added to the stream.</dd> 
<dt><i>userdata</i></dt> 
<dd>an opaque pointer provided to the callback for its own personal use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information. This only fails if <b>stream</b> is NULL.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAudioStreamGetCallback</b>(3)</p>
