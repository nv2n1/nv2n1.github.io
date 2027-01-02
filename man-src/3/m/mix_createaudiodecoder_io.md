---
title: "MIX_CreateAudioDecoder_IO(3)"
name: "mix_createaudiodecoder_io"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_createaudiodecoder_io/"
description: "MIX_CreateAudioDecoder_IO – Create a MIX_AudioDecoder from an SDL_IOStream."
---

<p>MIX_CreateAudioDecoder_IO – Create a <b>MIX_AudioDecoder</b> from an SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_AudioDecoder * MIX_CreateAudioDecoder_IO(SDL_IOStream *io, bool closeio, SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>Most apps won't need this, as SDL_mixer's usual interfaces will decode audio as needed. However, if one wants to decode an audio file into a memory buffer without playing it, this interface offers that.</p>
<p>This function allows properties to be specified. This is intended to supply file-specific settings, such as where to find SoundFonts for a MIDI file, etc. Most of the properties available to <b>MIX_LoadAudioWithProperties</b>() apply here, too. In most cases, the caller should pass a zero to specify no extra properties.</p>
<p>If <b>closeio</b> is true, then <b>io</b> will be closed when this decoder is done with it. If this function fails and <b>closeio</b> is true, then <b>io</b> will be closed before this function returns.</p>
<p>When done with the audio decoder, it can be destroyed with <b>MIX_DestroyAudioDecoder</b>().</p>
<p>This function requires SDL_mixer to have been initialized with a successful call to <b>MIX_Init</b>(), but does not need an actual <b>MIX_Mixer</b> to have been created.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>io</i></dt> 
<dd>the i/o stream from which to load data.</dd> 
<dt><i>closeio</i></dt> 
<dd>if true, close the i/o stream when done with it.</dd> 
<dt><i>props</i></dt> 
<dd>decoder-specific properties. May be zero.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an audio decoder, ready to decode.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_CreateAudioDecoder_IO</b>(3), <b>MIX_DecodeAudio</b>(3), <b>MIX_DestroyAudioDecoder</b>(3)</p>
