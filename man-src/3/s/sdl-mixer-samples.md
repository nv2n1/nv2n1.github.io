---
title: "SDL::Mixer::Samples(3)"
name: "sdl-mixer-samples"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-mixer-samples/"
description: "SDL::Mixer::Samples – functions for loading sound samples"
---

<p>SDL::Mixer::Samples – functions for loading sound samples</p> <h2>CATEGORY</h2>
<p>Mixer</p> <h2>METHODS</h2> <h3>get_num_chunk_decoders</h3>
<pre> my $num_decoders = SDL::Mixer::Samples::get_num_chunk_decoders();
</pre>
<p>Returns the number of available decoders.</p> <h3>get_chunk_decoder</h3>
<pre> my $decoder = SDL::Mixer::Samples::get_chunk_decoder( $num_decoder );
</pre>
<p>Returns the decoder for the given id.</p> <h3>load_WAV</h3>
<pre> my $mix_chunk = SDL::Mixer::Samples::load_WAV( $file );
</pre>
<p>&quot;load_WAV&quot; reads a file and passes it to SDL::Mixer::Samples::load_WAV_RW. SO this is a quick way to load a file into a chunk.</p>
<p>Example:</p>

<pre> my $chunk = SDL::Mixer::Samples::load_WAV('sample.wav');
 
 SDL::Mixer::Channels::play_channel(-1, $chunk, -1);
 SDL::delay(2000);
</pre> <h3>load_WAV_RW</h3>
<pre> my $mix_chunk = SDL::Mixer::Samples::load_WAV_RW( $rwops, $free );
</pre>
<p>&quot;load_WAV_RW&quot; is a macro that loads a sound sample from a a block of memory. It supports WAVE-, MOD-, MIDI-, OGG- and MP3 files (sometimes depends on compilation options). It accepts two arguments, the first being a RWops object from which to read and the second being a flag to free the source memory after loading is complete or not.</p>
<p>Returns a Mix_Chunk containing the whole sample on success, or &quot;undef&quot; on error.</p>
<p><b>Note</b>: Do not reuse the RWops-object for another call to this function!</p>
<p>Example:</p>

<pre> my $rwops = SDL::RWOps-&gt;new_file('sample.wav', 'r');
 
 my $chunk = SDL::Mixer::Samples::load_WAV_RW($rwops, 0);
 
 SDL::Mixer::Channels::play_channel(-1, $chunk, -1);
 SDL::delay(2000);
</pre> <h3>quick_load_WAV</h3>
<pre> SDL::Mixer::Samples::quick_load_WAV( $buf );
</pre>
<p>to be documented.</p> <h3>quick_load_RAW</h3>
<pre> SDL::Mixer::Samples::quick_load_RAW( $buf, $len );
</pre>
<p>to be documented.</p> <h3>volume_chunk</h3>
<pre> my $volume_before = SDL::Mixer::Samples::volume_chunk( $chunk, $new_volume );
</pre>
<p>&quot;volume_chunk&quot; let you set and get the volume of a chunk. When a chunk is created is volume is &quot;MIX_MAX_VOLUME&quot; (128).</p>
<p>If you pass -1 as $new_volume you just get its volume without changing it.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
