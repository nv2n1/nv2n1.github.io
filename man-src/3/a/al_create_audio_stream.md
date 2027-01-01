---
title: "al_create_audio_stream(3)"
name: "al_create_audio_stream"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_audio_stream/"
description: "al_create_audio_stream – Allegro 5 API"
---

<p>al_create_audio_stream – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
ALLEGRO_AUDIO_STREAM *al_create_audio_stream(size_t fragment_count,
   unsigned int frag_samples, unsigned int freq, ALLEGRO_AUDIO_DEPTH depth,
   ALLEGRO_CHANNEL_CONF chan_conf)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates an ALLEGRO_AUDIO_STREAM(3alleg5). The stream will be set to play by default. It will feed audio data from a buffer, which is split into a number of fragments.</p>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>fragment_count - How many fragments to use for the audio stream. Usually only two fragments are required - splitting the audio buffer in two halves. But it means that the only time when new data can be supplied is whenever one half has finished playing. When using many fragments, you usually will use fewer samples for one, so there always will be (small) fragments available to be filled with new data.</dd> 
<dt>•</dt> 
<dd>frag_samples - The size of a fragment in samples. See note and explanation below.</dd> 
<dt>•</dt> 
<dd>freq - The frequency, in Hertz.</dd> 
<dt>•</dt> 
<dd>depth - Must be one of the values listed for ALLEGRO_AUDIO_DEPTH(3alleg5).</dd> 
<dt>•</dt> 
<dd>chan_conf - Must be one of the values listed for ALLEGRO_CHANNEL_CONF(3alleg5).</dd>
</dl>
<p>A sample that is referred to by the <i>frag_samples</i> parameter refers to a sequence channel intensities. E.g. if you’re making a stereo stream with the <i>frag_samples</i> set to 4, then the layout of the data in the fragment will be:</p>
<dl> 
 
<dd> <pre>LRLRLRLR
    </pre> </dd>
</dl>
<p>Where L and R are the intensities for the left and right channels respectively. A single sample, then, refers to the LR pair in this example.</p>
<p>The choice of <i>fragment_count</i>, <i>frag_samples</i> and <i>freq</i> directly influences the audio delay. The delay in seconds can be expressed as:</p>
<dl> 
 
<dd> <pre>delay = fragment_count * frag_samples / freq
    </pre> </dd>
</dl>
<p>This is only the delay due to Allegro’s streaming, there may be additional delay caused by sound drivers and/or hardware.</p> <p><i>Note:</i> If you know the fragment size in bytes, you can get the size in samples like this:</p>
<dl> 
 
<dd> <pre>sample_size = al_get_channel_count(chan_conf) * al_get_audio_depth_size(depth);
samples = bytes_per_fragment / sample_size;
    </pre> </dd>
</dl>
<p>The size of the complete buffer is:</p>
<dl> 
 
<dd> <pre>buffer_size = bytes_per_fragment * fragment_count
    </pre> </dd>
</dl> <p><i>Note:</i> Unlike many Allegro objects, audio streams are not implicitly destroyed when Allegro is shut down. You must destroy them manually with al_destroy_audio_stream(3alleg5) before the audio system is shut down.</p>
