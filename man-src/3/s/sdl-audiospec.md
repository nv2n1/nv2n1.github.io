---
title: "SDL::AudioSpec(3)"
name: "sdl-audiospec"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-audiospec/"
description: "SDL::AudioSpec – SDL Bindings for structure SDL::AudioSpec"
---

<p>SDL::AudioSpec -- SDL Bindings for structure SDL::AudioSpec</p> <h2>CATEGORY</h2>
<p>Core, Audio, Structure</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL;
 use SDL::AudioSpec;
 
 SDL::init(SDL_INIT_AUDIO);
 
 my $audio_spec = SDL::AudioSpec-&gt;new();
 
     $audio_spec-&gt;freq(22050);          # 22050Hz - FM Radio quality
     $audio_spec-&gt;format(AUDIO_S16SYS); # 16-bit signed audio
     $audio_spec-&gt;samples(8192);        # Large audio buffer reduces risk of dropouts but increases response time
     $audio_spec-&gt;channels(1);          # Mono
     $audio_spec-&gt;callback('main::callback');
 
 sub callback
 {
     # do something here
 }</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;SDL::AudioSpec&quot; structure is used to describe the format of some audio data. This structure is used by &quot;SDL::Audio::open_audio&quot; and &quot;SDL::Audio::load_wav&quot;. While all fields are used by &quot;SDL::Audio::open_audio&quot;, only &quot;freq&quot;, &quot;format&quot;, &quot;samples&quot; and &quot;channels&quot; are used by &quot;SDL::Audio::load_wav&quot;. We will detail these common members here.</p> <h2>METHODS</h2> <h3>freq</h3>
<p>The number of samples sent to the sound device every second. Common values are 11025, 22050 and 44100. The higher the better.</p> <h3>format</h3>
<p>Specifies the size and type of each sample element. Values it can take are:</p>
<dl> 
<dt>AUDIO_U8</dt> 
<dd>Unsigned 8-bit samples.</dd> 
<dt>AUDIO_S8</dt> 
<dd>Signed 8-bit samples.</dd> 
<dt>AUDIO_U16 or AUDIO_U16LSB</dt> 
<dd>not supported by all hardware (unsigned 16-bit little-endian)</dd> 
<dt>AUDIO_S16 or AUDIO_S16LSB</dt> 
<dd>not supported by all hardware (signed 16-bit little-endian)</dd> 
<dt>AUDIO_U16MSB</dt> 
<dd>not supported by all hardware (unsigned 16-bit big-endian)</dd> 
<dt>AUDIO_S16MSB</dt> 
<dd>not supported by all hardware (signed 16-bit big-endian)</dd> 
<dt>AUDIO_U16SYS</dt> 
<dd>Either AUDIO_U16LSB or AUDIO_U16MSB depending on hardware CPU endianness</dd> 
<dt>AUDIO_S16SYS</dt> 
<dd>Either AUDIO_S16LSB or AUDIO_S16MSB depending on hardware CPU endianness</dd>
</dl> <h3>channels</h3>
<p>The number of separate sound channels. 1 is mono (single channel), 2 is stereo (dual channel).</p> <h3>samples</h3>
<p>When used with &quot;SDL::Audio::open_audio&quot; this refers to the size of the audio buffer in samples. A sample is a chunk of audio data of the size specified in format multiplied by the number of channels. When the &quot;SDL::AudioSpec&quot; is used with &quot;SDL::Audio::load_wav&quot; samples is set to 4096.</p> <h3>callback</h3>
<p>To be documented.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
