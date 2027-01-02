---
title: "SDL::Mixer(3)"
name: "sdl-mixer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-mixer/"
description: "SDL::Mixer – Sound and music functions"
---

<p>SDL::Mixer – Sound and music functions</p> <h2>CATEGORY</h2>
<p>Mixer</p> <h2>CONSTANTS</h2>
<p>The constants are exported by default. You can avoid this by doing:</p>

<pre> use SDL::Mixer ();
</pre>
<p>and access them directly:</p>

<pre> SDL::Mixer::MIX_DEFAULT_FREQUENCY;
</pre>
<p>or by choosing the export tags below:</p>
<p>Export tag: ':init'</p>

<pre> MIX_INIT_FLAC
 MIX_INIT_MOD
 MIX_INIT_MP3
 MIX_INIT_OGG
</pre>
<p>Export tag: ':defaults'</p>

<pre> MIX_CHANNELS
 MIX_DEFAULT_FORMAT
 MIX_DEFAULT_FREQUENCY
 MIX_DEFAULT_CHANNELS
 MIX_MAX_VOLUME
 MIX_CHANNEL_POST
</pre>
<p>Export tag: ':fading'</p>

<pre> MIX_NO_FADING
 MIX_FADING_OUT
 MIX_FADING_IN
</pre>
<p>Export tag: ':type'</p>

<pre> MUS_NONE
 MUS_CMD
 MUS_WAV
 MUS_MOD
 MUS_MID
 MUS_OGG
 MUS_MP3
 MUS_MP3_MAD
 MUS_MP3_FLAC
</pre>
<p>Export tag: ':format'</p>

<pre> AUDIO_U8
 AUDIO_S8
 AUDIO_U16LSB
 AUDIO_S16LSB
 AUDIO_U16MSB
 AUDIO_S16MSB
 AUDIO_U16
 AUDIO_S16 
 AUDIO_U16SYS
 AUDIO_S16SYS
</pre>
<p>Export tag: ':status'</p>

<pre> SDL_AUDIO_STOPPED
 SDL_AUDIO_PLAYING
 SDL_AUDIO_PAUSED
</pre> <h2>DESCRIPTION</h2>
<p>SDL::Mixer allows you to enable sound, alter music volume settings, and lets you play, pause and resume, as well as fading the sound and music in and out.</p> <h3>Supported Formats</h3>
<p>The SDL Mixer library is a multi-channel audio mixer. It supports <i>8 channels</i> of <b>16 bit</b> stereo audio, and a <i>single channel for music</i>.</p>
<p>You can use the channels to load samples (i.e. sound effects) in the following formats:</p>
<ul> <li>Microsoft WAVE files (WAV)</li> <li>Creative Labs VOC files (VOC)</li> <li>MIDI files (if compiled with Timidity)</li>
</ul>
<p>If you use MIDI, you should note that the process of mixing MIDI files to wave output is very CPU-intensive, so if playing regular WAVE files sound great, but playing MIDI files sound choppy, try using 8-bit audio, mono audio, or lower frequencies.</p>
<p>The music channel can play the following formats:</p>
<ul> <li>AIFF</li> <li>MOD (.mod .xm .s3m .669 .it .med and more - if compiled with libmikmod)</li> <li>OggVorbis (.ogg - if compiled with ogg/vorbis libraries)</li> <li>MP3 (if compiled with SMPEG or MAD libraries)</li> <li>FLAC (if compiled with FLAC library)</li>
</ul> <h2>METHODS</h2> <h3>init</h3>
<pre> my $init_flags = SDL::Mixer::init( $flags );
</pre>
<p>Loads dynamic libraries and prepares them for use. Flags should be one or more flags from init flags OR'd together. It returns the flags successfully initialized, or 0 on failure.</p>
<p>Example:</p>

<pre> use SDL::Mixer;
 
 my $init_flags = SDL::Mixer::init( MIX_INIT_MP3 | MIX_INIT_MOD | MIX_INIT_FLAC | MIX_INIT_OGG );
 
 print(&quot;We have MP3 support!\n&quot;)  if $init_flags &amp; MIX_INIT_MP3;
 print(&quot;We have MOD support!\n&quot;)  if $init_flags &amp; MIX_INIT_MOD;
 print(&quot;We have FLAC support!\n&quot;) if $init_flags &amp; MIX_INIT_FLAC;
 print(&quot;We have OGG support!\n&quot;)  if $init_flags &amp; MIX_INIT_OGG;
</pre>
<p>Flags:</p>
<ul> <li>MIX_INIT_MP3</li> <li>MIX_INIT_MOD</li> <li>MIX_INIT_FLAC</li> <li>MIX_INIT_OGG</li>
</ul>
<p><b>Note</b>: Only available for SDL_mixer &gt;= 1.2.10</p> <h3>quit</h3>
<pre> SDL::Mixer::quit();
</pre>
<p>This function unloads the libraries previously loaded with <b>init()</b>.</p>
<p><b>Note</b>: Only available for SDL_mixer &gt;= 1.2.10</p> <h3>linked_version</h3>
<pre> $version = SDL::Mixer::linked_version();
</pre>
<p>&quot;linked_version&quot; gives you the major-, minor-, and patchlevel for SDL_mixer. This way you can check if e.g. <b>init()</b> and <b>quit()</b> are available.</p>
<p>Example:</p>

<pre> use SDL::Mixer;
 use SDL::Version;
 
 my $version = SDL::Mixer::linked_version();
 printf(&quot;%d.%d.%d\n&quot;, $version-&gt;major, $version-&gt;minor, $version-&gt;patch); # prints &quot;1.2.8&quot; for me
</pre> <h3>open_audio</h3>
<pre> my $audio_opened = SDL::Mixer::open_audio( $frequency, $format, $channels, $chunksize );
</pre>
<p>&quot;open_audio&quot; will initialize SDL_mixer if it is not yet initialized, see note. SDL_mixer may not be able to provide the exact specifications your provided, however it will automatically translate between the expected format and the real one. You can retrieve the real format using query_spec.</p>
<p>Returns 0 on success, -1 on error.</p>
<p><b>Note</b>: You must not use &quot;AUDIO_S16&quot;, &quot;AUDIO_U16&quot;, &quot;AUDIO_S16LSB&quot;, or &quot;AUDIO_U16LSB.&quot; They are not portable, and SDL will not return an error code when they fail. The result will be a horrible staticy noise. You can usually use &quot;AUDIO_S16SYS&quot;, though not always. Future versions of SDL should take this parameter only as a hint, then read back the value that the OS (for example, OSS or ALSA) has chosen to use in case the desired audio type is not supported.</p>
<p><b>Note</b>: When already initialized, this function will not re-initialize SDL_mixer, nor fail. It will merely increment the number of times SDL::Mixer::close_audio must be called to actually get it to uninitialize. This serves as a very simplistic method for multiple application components to use SDL_mixer without necessitating a great deal of inter-component awareness. Be warned however that in such a situation, the latest components to initialize SDL_mixer will probably not get the SDL_mixer settings they're expecting.</p>
<p>Example:</p>

<pre> use SDL;
 use SDL::Mixer;
 
 printf(&quot;Error initializing SDL_mixer: %s\n&quot;, SDL::get_error()) unless SDL::Mixer::open_audio(44100, AUDIO_S16, 2, 1024) == 0;
</pre> <h3>close_audio</h3>
<pre> SDL::Mixer::close_audio();
</pre>
<p>Close the mixer and halting all playing audio. This function does not return anything.</p> <h3>query_spec</h3>
<pre> my @query_spec = @{ SDL::Mixer::query_spec() };
</pre>
<p>Find out what the actual audio device parameters are. This function returns 1 as first array element (status) if the audio has been opened, 0 otherwise.</p>
<p>Example:</p>

<pre> use SDL::Mixer;
 
 my ($status, $freq, $format, $channels) = @{ SDL::Mixer::query_spec() };
 
 printf(&quot;%s, %s, %s, %s\n&quot;, $status, $freq, $format, $channels);
</pre> <h2>SEE ALSO</h2>
<p>perl, SDL::Mixer::Channels, SDL::Mixer::Effects, SDL::Mixer::Groups, SDL::Mixer::Music.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
