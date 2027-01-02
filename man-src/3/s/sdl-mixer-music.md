---
title: "SDL::Mixer::Music(3)"
name: "sdl-mixer-music"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-mixer-music/"
description: "SDL::Mixer::Music – functions for music"
---

<p>SDL::Mixer::Music – functions for music</p> <h2>CATEGORY</h2>
<p>Mixer</p> <h2>METHODS</h2> <h3>load_MUS</h3>
<pre> my $music = SDL::Mixer::Music::load_MUS( $file );
</pre>
<p>&quot;load_MUS&quot; loads a music file into a &quot;SDL::Mixer::MixMusic&quot; structure. This can be passed to play_music.</p> <h3>load_MUS_RW</h3>
<pre> my $music = SDL::Mixer::Music::load_MUS_RW( $rwops );
</pre>
<p>&quot;load_MUS_RW&quot; does the same like &quot;load_MUS&quot; except that it accepts an SDL::RWOps-object rather than a filename.</p>
<p>Example for loading music from a variable:</p>

<pre> use SDL;
 use SDL::Mixer;
 use SDL::Mixer::Music;
 use SDL::RWOps;
 
 [...]
 
 my $rwops = SDL::RWOps-&gt;new_const_mem( $scalar_holding_music );
 my $music = SDL::Mixer::Music::load_MUS_RW( $rwops );
</pre>
<p><b>Note:</b> You need at least libSDL_mixer 1.2.7 for this feature.</p> <h3>hook_music</h3>
<pre> SDL::Mixer::Music::hook_music( $callback, $position );
</pre>
<p>This sets up a custom music player function, so you can pass your own audio stream data into the SDL::Mixer. The function will be called with &quot;position&quot; passed into the first parameter when the &quot;callback&quot; is called. The audio stream buffer has to be filled with length bytes of music (2nd parameter). The music player will then be called automatically when the mixer needs it. Music playing will start as soon as this is called. All the music playing and stopping functions have no effect on music after this. Pause and resume will work. Using a custom music player and the internal music player is not possible, the custom music player takes priority.</p>
<p>To stop the custom music player call hook_music() without arguments.</p>
<p><b>Note</b>: NEVER call &quot;SDL::Mixer&quot; functions, nor SDL::Audio::lock, from a callback function.</p>
<p><b>Note</b>: At program termination also call SDL::Mixer::Music::hook_music() to stop this callback.</p>
<p>Example:</p>

<pre> sub callback
 {
     my $position = shift; # position (first time its 0, on each call $length is added)
     my $length   = shift; # length of bytes we have to put in stream
     my @stream   = '';
 
     printf(&quot;position=%8d, stream length=%6d\n&quot;, $position, $length);
 
     for(my $i = 0; $i &lt; $length; $i++)
     {
         push(@stream, (($i + $position) &amp; 0xFF));
     }
 
     return @stream;
 }
 
 SDL::Mixer::Music::hook_music( 'main::callback', 0 );
</pre> <h3>hook_music_finished</h3>
<pre> SDL::Mixer::Music::hook_music_finished( 'main::callback' );
</pre>
<p>This callback is called when music called by e.g. SDL::Mixer::Music::play_music or SDL::Mixer::Music::fade_in_music stops naturally. This happens when the music is over or is fading out.</p>
<p><b>Note</b>: If you play music via SDL::Mixer::Music::hook_music, this callback will never be called.</p>
<p>Example:</p>

<pre> my $music_is_playing = 0;
 my @music            = qw(first.mp3 next.mp3 other.mp3 last.mp3);
 sub callback
 {
     $music_is_playing = 0;
 }
 
 SDL::Mixer::Music::hook_music_finished( 'main::callback' );
 
 foreach my $this_song ( @music )
 {
     SDL::Mixer::Music::play_music( $this_song, 0 );
     $music_is_playing = 1;
 
     SDL::delay( 100 ) while( $music_is_playing );
 }
 
 SDL::Mixer::Music::hook_music_finished(); # cleanup
</pre> <h3>get_music_hook_data</h3>
<pre> my $position = SDL::Mixer::Music::get_music_hook_data();
</pre>
<p>Returns the &quot;position&quot; (first) parameter that will be passed to SDL::Mixer::Music::hook_music's callback.</p> <h3>play_music</h3>
<pre> my $play_music = SDL::Mixer::Music::play_music( $mix_music, $loops );
</pre>
<p>&quot;play_music&quot; plays a given &quot;SDL::Mixer::MixMusic&quot;. Passing -1 to $loops will loop the music infinitely.</p>
<p>Example:</p>

<pre> my $music = SDL::Mixer::Music::load_MUS( 'music.mp3' );
 
 unless(SDL::Mixer::Music::play_music($sample_music, -1))
 {
     print(&quot;Something went wrong!\n&quot;);
 }
</pre> <h3>fade_in_music</h3>
<pre> my $music = SDL::Mixer::Music::fade_in_music( $mix_music, $loops, $ms );
</pre>
<p>Same as SDL::Mixer::Music::play_music but you can specify the fade-in time by $ms.</p> <h3>fade_out_music</h3>
<pre> my $fading_music = SDL::Mixer::Music::fade_out_music( $ms );
</pre>
<p>&quot;fade_out_music&quot; fades out the music with a duration specified in &quot;ms&quot; in milliseconds.</p>
<p>Returns the the number of channels that will be faded out.</p> <h3>fading_music</h3>
<pre> my $fading_music = SDL::Mixer::Music::fading_music();
</pre>
<p>Returns one of the following:</p>
<ul> <li>MIX_NO_FADING</li> <li>MIX_FADING_OUT</li> <li>MIX_FADING_IN</li>
</ul> <h3>volume_music</h3>
<pre> my $volume_before = SDL::Mixer::Music::volume_music( $new_volume );
</pre>
<p>&quot;volume_music&quot; set the volume in $new_volume and returns the volume that was set before. Passing -1 as argument causes only to return the current volume.</p>
<p>Volume is between 0 (silence) and &quot;MIX_MAX_VOLUME = 128&quot;.</p>
<p>Example:</p>

<pre> # set the music volume to 1/2 maximum, and then check it
 printf( &quot;volume was    : %d\n&quot;, SDL::Mixer::Music::volume_music( MIX_MAX_VOLUME / 2 ) );
 printf( &quot;volume is now : %d\n&quot;, SDL::Mixer::Music::volume_music( -1 ) );
</pre> <h3>halt_music</h3>
<pre> SDL::Mixer::Music::halt_music();
</pre>
<p>Halts the music.</p> <h3>pause_music</h3>
<pre> SDL::Mixer::Music::pause_music();
</pre>
<p>Pauses the music.</p> <h3>resume_music</h3>
<pre> SDL::Mixer::Music::resume_music();
</pre>
<p>Resumes the music.</p> <h3>rewind_music</h3>
<pre> SDL::Mixer::Music::rewind_music();
</pre>
<p>Rewinds the music.</p> <h3>set_music_position</h3>
<pre> SDL::Mixer::Music::set_music_position( $position );
</pre>
<p>Set the position of the currently playing music. The position takes different meanings for different music sources. It only works on the music sources listed below.</p>
<dl> 
<dt>MOD</dt> 
<dd>The double is cast to Uint16 and used for a pattern number in the module. Passing zero is similar to rewinding the song.</dd> 
<dt>OGG</dt> 
<dd>Jumps to position seconds from the beginning of the song.</dd> 
<dt>MP3</dt> 
<dd>Jumps to position seconds from the current position in the stream. So you may want to call SDL::Mixer::Music::rewind_music before this. Does not go in reverse... negative values do nothing.</dd>
</dl>
<p>Returns: 0 on success, or -1 if the codec doesn't support this function.</p> <h3>paused_music</h3>
<pre> my $paused = SDL::Mixer::Music::paused_music();
</pre>
<p>Returns 1 if the music is paused, otherwise 0.</p> <h3>playing_music</h3>
<pre> my $playing_music = SDL::Mixer::Music::playing_music();
</pre>
<p>Returns 1 if the music is playing sound, otherwise 0. It doesn't check if the music is paused.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
