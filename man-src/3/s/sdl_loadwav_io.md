---
title: "SDL_LoadWAV_IO(3)"
name: "sdl_loadwav_io"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_loadwav_io/"
description: "SDL_LoadWAV_IO – Load the audio data of a WAVE file into memory."
---

<p>SDL_LoadWAV_IO – Load the audio data of a WAVE file into memory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_LoadWAV_IO(SDL_IOStream *src, bool closeio, SDL_AudioSpec *spec, Uint8 **audio_buf, Uint32 *audio_len);</code></pre><h2>DESCRIPTION</h2>
<p>Loading a WAVE file requires <b>src</b>,</p>
<p><b>spec</b>,</p>
<p><b>audio_buf</b> and <b>audio_len</b> to be valid pointers. The entire data portion of the file is then loaded into memory and decoded if necessary.</p>
<p>Supported formats are RIFF WAVE files with the formats PCM (8, 16, 24, and 32 bits), IEEE Float (32 bits), Microsoft ADPCM and IMA ADPCM (4 bits), and A-law and mu-law (8 bits). Other formats are currently unsupported and cause an error.</p>
<p>If this function succeeds, the return value is zero and the pointer to the audio data allocated by the function is written to <b>audio_buf</b> and its length in bytes to <b>audio_len</b>. The <b>SDL_AudioSpec</b> members <b>freq</b>,</p>
<p><b>channels</b>, and <b>format</b> are set to the values of the audio data in the buffer.</p>
<p>It's necessary to use <b>SDL_free</b>() to free the audio data returned in <b>audio_buf</b> when it is no longer used.</p>
<p>Because of the underspecification of the .WAV format, there are many problematic files in the wild that cause issues with strict decoders. To provide compatibility with these files, this decoder is lenient in regards to the truncation of the file, the fact chunk, and the size of the RIFF chunk. The hints <b>SDL_HINT_WAVE_RIFF_CHUNK_SIZE</b>, <b>SDL_HINT_WAVE_TRUNCATION</b>, and <b>SDL_HINT_WAVE_FACT_CHUNK</b> can be used to tune the behavior of the loading process.</p>
<p>Any file that is invalid (due to truncation, corruption, or wrong values in the headers), too big, or unsupported causes an error. Additionally, any critical I/O error from the data source will terminate the loading process with an error. The function returns NULL on error and in all cases (with the exception of <b>src</b> being NULL), an appropriate error message will be set.</p>
<p>It is required that the data source supports seeking.</p>
<p>Example:</p>

<dl> 
 
<dd> <pre>SDL_LoadWAV_IO(SDL_IOFromFile(&quot;sample.wav&quot;, &quot;rb&quot;), true, &amp;spec, &amp;buf, &amp;len);
    </pre> </dd>
</dl>
<p>Note that the <b>SDL_LoadWAV</b> function does this same thing for you, but in a less messy way:</p>

<dl> 
 
<dd> <pre>SDL_LoadWAV(&quot;sample.wav&quot;, &amp;spec, &amp;buf, &amp;len);
    </pre> </dd>
</dl> <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the data source for the WAVE data.</dd> 
<dt><i>closeio</i></dt> 
<dd>if true, calls <b>SDL_CloseIO</b>() on <b>src</b> before returning, even in the case of an error.</dd> 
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
<p><b>SDL_free</b>(3), <b><a href="/docs/linux/man/3-sdl_loadwav/">SDL_LoadWAV</a></b>(3)</p>
