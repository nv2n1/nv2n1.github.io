---
title: "SDL_GetAudioPlaybackDevices(3)"
name: "sdl_getaudioplaybackdevices"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudioplaybackdevices/"
description: "SDL_GetAudioPlaybackDevices – Get a list of currently-connected audio playback devices."
---

<p>SDL_GetAudioPlaybackDevices – Get a list of currently-connected audio playback devices.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
SDL_AudioDeviceID * SDL_GetAudioPlaybackDevices(int *count);</code></pre><h2>DESCRIPTION</h2>
<p>This returns of list of available devices that play sound, perhaps to speakers or headphones (&quot;playback&quot; devices). If you want devices that record audio, like a microphone (&quot;recording&quot; devices), use <b>SDL_GetAudioRecordingDevices</b>() instead.</p>
<p>This only returns a list of physical devices; it will not have any device IDs returned by <b>SDL_OpenAudioDevice</b>().</p>
<p>If this function returns NULL, to signify an error, <b>*count</b> will be set to zero.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of devices returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a 0 terminated array of device instance IDs or NULL on error; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenAudioDevice</b>(3), <b>SDL_GetAudioRecordingDevices</b>(3)</p>
