---
title: "sdl_loadwav(3)"
name: "sdl_loadwav"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_loadwav/"
description: "SDL_LoadWAV – Loads a WAV from a file path."
---

<p>SDL_LoadWAV – Loads a WAV from a file path.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_LoadWAV(const char *path, SDL_AudioSpec *spec, Uint8 **audio_buf, Uint32 *audio_len);</code></pre><h2>DESCRIPTION</h2>
<p>This is a convenience function that is effectively the same as:</p>

<dl> 
 
<dd> <pre>SDL_LoadWAV_IO(SDL_IOFromFile(path, &quot;rb&quot;), true, spec, audio_buf, audio_len);
    </pre> </dd>
</dl> <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>path</i></dt> 
<dd>the file path of the WAV file to open.</dd> 
<dt><i>spec</i></dt> 
<dd>a pointer to an <b>SDL_AudioSpec</b> that will be set to the WAVE data's format details on successful return.</dd> 
<dt><i>audio_buf</i></dt> 
<dd>a pointer filled with the audio data, allocated by the function.</dd> 
<dt><i>audio_len</i></dt> 
<dd>a pointer filled with the length of the audio data buffer in bytes.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success. <b>audio_buf</b> will be filled with a pointer to an allocated buffer containing the audio data, and <b>audio_len</b> is filled with the length of that audio buffer in bytes.</p>
<p>This function returns false if the .WAV file cannot be opened, uses an unknown data format, or is corrupt; call <b>SDL_GetError</b>() for more information.</p>
<p>When the application is done with the data returned in <b>audio_buf</b>, it should call <b>SDL_free</b>() to dispose of it.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_free</b>(3), <b>SDL_LoadWAV_IO</b>(3)</p>
