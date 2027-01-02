---
title: "SDL::Mixer::Channels(3)"
name: "sdl-mixer-channels"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-mixer-channels/"
description: "SDL::Mixer::Channels – SDL::Mixer channel functions and bindings"
---

<p>SDL::Mixer::Channels -- SDL::Mixer channel functions and bindings</p> <h2>CATEGORY</h2>
<p>Mixer</p>  <h2>METHODS</h2> <h3>allocate_channels</h3>
<pre> my $ret = SDL::Mixer::Channels::allocate_channels( $number_of_channels );
</pre>
<p>Dynamically change the number of channels managed by the mixer. If decreasing the number of channels, the upper channels are stopped. This function returns the new number of allocated channels.</p>
<p>Example</p>

<pre> use SDL::Mixer::Channels;
 
 printf(&quot;We got %d channels!\n&quot;, SDL::Mixer::Channels::allocate_channels( 8 ) );
</pre> <h3>volume</h3>
<pre> my $prev_volume = SDL::Mixer::Channels::volume( $channel_number, $volume );
</pre>
<p>&quot;volume&quot; changes the volume of the channel specified in channel by the amount set in volume. The range of volume is from 0 to &quot;MIX_MAX_VOLUME&quot; which is 128. Passing -1 to channel will change the volume of all channels. If the specified volume is -1, it will just return the current volume.</p>
<p>Returns the previously set volume of the channel.</p> <h3>play_channel</h3>
<pre> my $channel_number = SDL::Mixer::Channels::play_channel( $channel, $chunk, $loops );
</pre>
<p>&quot;play_channel&quot; will play the specified &quot;chunk&quot; over the specified &quot;channel&quot;. SDL_mixer will choose a channel for you if you pass -1 for &quot;channel&quot;.</p>
<p>The chunk will be looped &quot;loops&quot; times, the total number of times played will be &quot;loops+1&quot;. Passing -1 will loop the chunk infinitely.</p>
<p>Returns the channel the chunk will be played on, or -1 on error.</p>
<p>Example:</p>

<pre> use SDL::Mixer;
 use SDL::Mixer::Channels;
 use SDL::Mixer::Samples;
 
 SDL::init(SDL_INIT_AUDIO);
 SDL::Mixer::open_audio( 44100, SDL::Constants::AUDIO_S16, 2, 4096 );
 
 my $chunk = SDL::Mixer::Samples::load_WAV('sample.wav');
 
 SDL::Mixer::Channels::play_channel( -1, $chunk, -1 );
 
 SDL::delay(1000);
 SDL::Mixer::close_audio();
</pre> <h3>play_channel_timed</h3>
<pre> my $channel = SDL::Mixer::Channels::play_channel_timed( $channel, $chunk, $loops, $ticks );
</pre>
<p>Same as play_channel but you can specify the time it will play by $ticks.</p> <h3>fade_in_channel</h3>
<pre> my $channel = SDL::Mixer::Channels::fade_in_channel( $channel, $chunk, $loops, $ms );
</pre>
<p>Same as play_channel but you can specify the fade-in time by $ms.</p> <h3>fade_in_channel_timed</h3>
<pre> my $channel = SDL::Mixer::Channels::fade_in_channel_timed( $channel, $chunk, $loops, $ms, $ticks );
</pre>
<p>Same as fade_in_channel but you can specify the time how long the chunk will be played by $ticks.</p> <h3>pause</h3>
<pre> SDL::Mixer::Channels::pause( $channel );
</pre>
<p>Pauses the given channel or all by passing -1.</p> <h3>resume</h3>
<pre> SDL::Mixer::Channels::resume( $channel );
</pre>
<p>Resumes the given channel or all by passing -1.</p> <h3>halt_channel</h3>
<pre> SDL::Mixer::Channels::halt_channel( $channel );
</pre>
<p>Stops the given channel or all by passing -1.</p> <h3>expire_channel</h3>
<pre> my $channels = SDL::Mixer::Channels::expire_channel( $channel, $ticks );
</pre>
<p>Stops the given channel (or -1 for all) after the time specified by $ticks (in milliseconds).</p>
<p>Returns the number of affected channels.</p> <h3>fade_out_channel</h3>
<pre> my $fading_channels = SDL::Mixer::Channels::fade_out_channel( $which, $ms );
</pre>
<p>&quot;fade_out_channel&quot; fades out a channel specified in &quot;which&quot; with a duration specified in &quot;ms&quot; in milliseconds.</p>
<p>Returns the the number of channels that will be faded out.</p> <h3>channel_finished</h3>
<pre> SDL::Mixer::Channels::channel_finished( $callback );
</pre>
<p>Add your own callback when a channel has finished playing. &quot;NULL&quot; to disable callback. The callback may be called from the mixer's audio callback or it could be called as a result of halt_channel, etc. do not call &quot;lock_audio&quot; from this callback; you will either be inside the audio callback, or SDL_mixer will explicitly lock the audio before calling your callback.</p>
<p>Example 1:</p>

<pre> my $callback = sub{ printf(&quot;[channel_finished] callback called for channel %d\n&quot;, shift); };
 
 SDL::Mixer::Channels::channel_finished( $callback );
</pre>
<p>Example 2:</p>

<pre> sub callback
 {
     ...
 }
 
 SDL::Mixer::Channels::channel_finished( \&amp;callback );
</pre> <h3>playing</h3>
<pre> my $playing = SDL::Mixer::Channels::playing( $channel );
</pre>
<p>Returns 1 if the given channel is playing sound, otherwise 0. It doesn't check if the channel is paused.</p>
<p><b>Note</b>: If you pass -1 you will get the number of playing channels.</p> <h3>paused</h3>
<pre> my $paused = SDL::Mixer::Channels::paused( $channel );
</pre>
<p>Returns 1 if the given channel is paused, otherwise 0.</p>
<p><b>Note</b>: If you pass -1 you will get the number of paused channels.</p> <h3>fading_channel</h3>
<pre> my $fading_channel = SDL::Mixer::Channels::fading_channel( $channel );
</pre>
<p>Returns one of the following for the given channel:</p>
<ul> <li>MIX_NO_FADING</li> <li>MIX_FADING_OUT</li> <li>MIX_FADING_IN</li>
</ul>
<p><b>Note</b>: Never pass -1 to this function!</p> <h3>get_chunk</h3>
<pre> my $chunk = SDL::Mixer::Channels::get_chunk( $channel );
</pre>
<p>&quot;get_chunk&quot; gets the most recent sample chunk played on channel. This chunk may be currently playing, or just the last used.</p>
<p><b>Note</b>: Never pass -1 to this function!</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
