---
title: "SDLx::Sound(3)"
name: "sdlx-sound"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-sound/"
description: "SDLx::Sound – SDL sound extension"
---

<p>SDLx::Sound – SDL sound extension</p> <h2>CATEGORY</h2>
<p>Extension</p> <h2>SYNOPSIS</h2>
<pre><code>    use SDLx::Sound;
    my $snd = SDLx::Sound-&gt;new();
    
    # loads and plays a single sound now
    $snd-&gt;play('myfile.wav');
    # load a single file
    $snd-&gt;load('theSound.aif');
    # plays it or all loaded files
    $snd-&gt;play();
    # more sounds
    my %files = (
        channel_01 =&gt; "/my_sound1.wav",
        channel_02 =&gt; "/my_sound2.ogg"
    );
    # times sounds bangs
    my %times = (
        channel_01 =&gt; 0,      # start
        channel_01 =&gt; 1256,   # milliseconds
        channel_02 =&gt; 2345
    );
    
    # Load files in channels for realtime play
    $snd-&gt;load(%files);
    # sets sound channel_01 loudness
    $snd-&gt;loud('channel_01', 80);       # loud at 80%
    $snd-&gt;play(%times);                 # play loaded files at times
    $snd-&gt;play;                         # play again
    # plays sound channel_01 at 578 milliseconds from now
    $snd-&gt;play('channel_01', 578);
    # fades sound 
    $snd-&gt;fade('channel_02', 2345, 3456, -20);
    # in a single act do the whole Sound
    my $snd = SDLx::Sound-&gt;new(
        files =&gt; (
            channel_01 =&gt; "/my_sound1.wav",
            channel_02 =&gt; "/my_sound2.ogg"
 
        ), 
        loud  =&gt; (
            channel_01 =&gt; 80,
            channel_02 =&gt; 75
        ),
        times =&gt; (
            channel_01 =&gt; 0,      # start
            channel_01 =&gt; 1256,   # milliseconds
            channel_02 =&gt; 2345
        ),
        fade  =&gt; (
            channel_02 =&gt; [2345, 3456, -20]
        )
    )-&gt;play();</code></pre><h2>DESCRIPTION</h2>
<p>You can think about the SDLx::Sound at 2 approaches.</p>
<ul> <li>A simple sound or</li> <li>The sound of your game or app.</li>
</ul>
<p>Your application will say what the best approach.</p>
<p>In a taste that resembles to perl and to SDL, our SDLx:Sound hooks at SDL::Audio and SDL::Mixer with a graceful and simple interface that can offer to monks a modern perlish way to manage sounds.</p>
<p>An SDLx::Sound object can load sounds from filesystem, play it, adjust this loudness level or stops the sound.</p>
<p>Each sound will play in the next available channel, so it can be handled isolately.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Returns a new instance of SDLx::Sound</p> <h3>load</h3> <h3>play</h3>
<pre> $sdlx_sound-&gt;play('file.wav');
</pre>
<p>Play a file</p> <h3>pause</h3> <h3>resume</h3> <h3>stop</h3> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
