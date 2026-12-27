---
title: "SDL_SetAudioStreamGetCallback(3)"
name: "sdl_setaudiostreamgetcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setaudiostreamgetcallback/"
description: "SDL_SetAudioStreamGetCallback – Set a callback that runs when data is requested from an audio stream."
---

<p>SDL_SetAudioStreamGetCallback – Set a callback that runs when data is requested from an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_SetAudioStreamGetCallback(SDL_AudioStream *stream, SDL_AudioStreamCallback callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>This callback is called _before_ data is obtained from the stream, giving the callback the chance to add more on-demand.</p>
<p>The callback can (optionally) call <b>SDL_PutAudioStreamData</b>() to add more audio to the stream during this call; if needed, the request that triggered this callback will obtain the new data immediately.</p>
<p>The callback's <b>additional_amount</b> argument is roughly how many bytes of _unconverted_ data (in the stream's input format) is needed by the caller, although this may overestimate a little for safety. This takes into account how much is already in the stream and only asks for any extra necessary to resolve the request, which means the callback may be asked for zero bytes, and a different amount on each call.</p>
<p>The callback is not required to supply exact amounts; it is allowed to supply too much or too little or none at all. The caller will get what's available, up to the amount they requested, regardless of this callback's outcome.</p>
<p>Clearing or flushing an audio stream does not call this callback.</p>
<p>This function obtains the stream's lock, which means any existing callback (get or put) in progress will finish running before setting the new callback.</p>
<p>Setting a NULL function turns off the callback.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream to set the new callback on.</dd> 
<dt><i>callback</i></dt> 
<dd>the new callback function to call when data is requested from the stream.</dd> 
<dt><i>userdata</i></dt> 
<dd>an opaque pointer provided to the callback for its own personal use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information. This only fails if <b>stream</b> is NULL.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAudioStreamPutCallback</b>(3)</p>
