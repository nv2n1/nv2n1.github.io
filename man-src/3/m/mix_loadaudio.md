---
title: "MIX_LoadAudio(3)"
name: "mix_loadaudio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_loadaudio/"
description: "MIX_LoadAudio – Load audio for playback from a file."
---

<p>MIX_LoadAudio – Load audio for playback from a file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Audio * MIX_LoadAudio(MIX_Mixer *mixer, const char *path, bool predecode);</code></pre><h2>DESCRIPTION</h2>
<p>This is equivalent to calling:</p>

<dl> 
 
<dd> <pre>MIX_LoadAudio_IO(mixer, SDL_IOFromFile(path, &quot;rb&quot;), predecode, true);
    </pre> </dd>
</dl>
<p>This function loads data from a path on the filesystem. There is also a version that loads from an SDL_IOStream <b></b>(<b>MIX_LoadAudio_IO</b>()), and one that accepts properties for ultimate control <b></b>(<b>MIX_LoadAudioWithProperties</b>()).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>a mixer this audio is intended to be used with. May be NULL.</dd> 
<dt><i>path</i></dt> 
<dd>the path on the filesystem to load data from.</dd> 
<dt><i>predecode</i></dt> 
<dd>if true, data will be fully uncompressed before returning.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an audio object that can be used to make sound on a mixer, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_DestroyAudio</b>(3), <b>MIX_SetTrackAudio</b>(3), <b>MIX_LoadAudio_IO</b>(3), <b>MIX_LoadAudioWithProperties</b>(3)</p>
