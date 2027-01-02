---
title: "Audio::MPD(3)"
name: "audio-mpd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-mpd/"
description: "Audio::MPD – class to talk to MPD (Music Player Daemon) servers"
---

<p>Audio::MPD – class to talk to MPD (Music Player Daemon) servers</p> <h2>VERSION</h2>
<p>version 2.004</p> <h2>SYNOPSIS</h2>
<pre><code>    use Audio::MPD;
    my $mpd = Audio::MPD-&gt;new;
    $mpd-&gt;play;
    sleep 10;
    $mpd-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>Audio::MPD gives a clear object-oriented interface for talking to and controlling MPD (Music Player Daemon) servers. A connection to the MPD server is established as soon as a new Audio::MPD object is created.</p>
<p>Since mpd is still in 0.x versions, Audio::MPD sticks to latest mpd (0.15 as time of writing) protocol &amp; behaviour, and does <b>not</b> try to maintain backward compatibility.</p>
<p>Note that the module will by default connect to mpd before sending any command, and will disconnect after the command has been issued. This scheme is far from optimal, but allows us not to care about timeout disconnections. Because of that, the &quot;idle&quot; command (new in mpd 0.14) is <b>not</b> (and will not) be supported in Audio::MPD. This will be implemented in POE::Component::Client::MPD.</p>
<p><b>/!\</b> Note that Audio::MPD is using high-level, blocking sockets. This means that if the mpd server is slow, or hangs for whatever reason, or even crash abruptly, the program will be hung forever in this sub. The POE::Component::Client::MPD module is way safer - you're advised to use it instead of Audio::MPD. Or you can try to set &quot;conntype&quot; to $REUSE (see Audio::MPD constructor for more details), but you would be then on your own to deal with disconnections.</p> <h3>Searching the collection</h3>
<p>To search the collection, use the &quot;collection()&quot; accessor, returning the associated Audio::MPD::Collection object. You will then be able to call:</p>

<pre>    $mpd-&gt;collection-&gt;all_songs;
</pre>
<p>See Audio::MPD::Collection documentation for more details on available methods.</p> <h3>Handling the playlist</h3>
<p>To update the playlist, use the &quot;playlist()&quot; accessor, returning the associated Audio::MPD::Playlist object. You will then be able to call:</p>

<pre>    $mpd-&gt;playlist-&gt;clear;
</pre>
<p>See Audio::MPD::Playlist documentation for more details on available methods.</p> <h2>ATTRIBUTES</h2> <h3>host</h3>
<p>The hostname where MPD is running. Defaults to environment var &quot;MPD_HOST&quot;, then to 'localhost'. Note that &quot;MPD_HOST&quot; can be of the form &quot;password@host:port&quot; (each of &quot;password@&quot; or &quot;:port&quot; can be omitted).</p> <h3>port</h3>
<p>The port that MPD server listens to. Defaults to environment var &quot;MPD_PORT&quot;, then to parsed &quot;MPD_HOST&quot; (cf above), then to 6600.</p> <h3>password</h3>
<p>The password to access special MPD functions. Defaults to environment var &quot;MPD_PASSWORD&quot;, then to parsed &quot;MPD_HOST&quot; (cf above), then to empty string.</p> <h3>conntype</h3>
<p>Change how the connection to mpd server is handled. It should be of a &quot;CONNTYPE&quot; type (cf Audio::MPD::Types). Use either the &quot;reuse&quot; string to reuse the same connection or &quot;once&quot; to open a new connection per command (default).</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $mpd = Audio::MPD-&gt;new( \%opts );
</pre>
<p>This is the constructor for Audio::MPD. One can specify any of the attributes (cf above).</p> <h2>CONTROLLING THE SERVER</h2> <h3>ping</h3>
<pre>    $mpd-&gt;ping;
</pre>
<p>Sends a ping command to the mpd server.</p> <h3>version</h3>
<pre>    my $version = $mpd-&gt;version;
</pre>
<p>Return mpd's version number as advertised during connection. Note that mpd returns <b>protocol</b> version when connected. This protocol version can differ from the real mpd version. eg, mpd version 0.13.2 is &quot;speaking&quot; and thus advertising version 0.13.0.</p> <h3>kill</h3>
<pre>    $mpd-&gt;kill;
</pre>
<p>Send a message to the MPD server telling it to shut down.</p> <h3>set_password</h3>
<pre>    $mpd-&gt;set_password( [$password] );
</pre>
<p>Change password used to communicate with MPD server to $password. Empty string is assumed if $password is not supplied.</p> <h3>updatedb</h3>
<pre>    $mpd-&gt;updatedb( [$path] );
</pre>
<p>Force mpd to recan its collection. If $path (relative to MPD's music directory) is supplied, MPD will only scan it - otherwise, MPD will rescan its whole collection.</p> <h3>urlhandlers</h3>
<pre>    my @handlers = $mpd-&gt;urlhandlers;
</pre>
<p>Return an array of supported URL schemes.</p> <h2>HANDLING VOLUME &amp; OUTPUT</h2> <h3>volume</h3>
<pre>    $mpd-&gt;volume( [+][-]$volume );
</pre>
<p>Sets the audio output volume percentage to absolute $volume. If $volume is prefixed by '+' or '-' then the volume is changed relatively by that value.</p> <h3>outputs</h3>
<pre>    my @outputs = $mpd-&gt;outputs( );
</pre>
<p>Return a list of &quot;Audio::MPD::Common::Outputs&quot; with all outputs available within MPD.</p> <h3>output_enable</h3>
<pre>    $mpd-&gt;output_enable( $output );
</pre>
<p>Enable the specified audio output. $output is the ID of the audio output.</p> <h3>output_disable</h3>
<pre>    $mpd-&gt;output_disable( $output );
</pre>
<p>Disable the specified audio output. $output is the ID of the audio output.</p> <h2>RETRIEVING INFO FROM CURRENT STATE</h2> <h3>stats</h3>
<pre>    my $stats = $mpd-&gt;stats;
</pre>
<p>Return an Audio::MPD::Common::Stats object with the current statistics of MPD. See the associated pod for more information.</p> <h3>status</h3>
<pre>    my $status = $mpd-&gt;status;
</pre>
<p>Return an Audio::MPD::Common::Status object with various information on current MPD server settings. See the associated pod for more information.</p> <h3>current</h3>
<pre>    my $song = $mpd-&gt;current;
</pre>
<p>Return an Audio::MPD::Common::Item::Song representing the song currently playing.</p> <h3>song</h3>
<pre>    my $song = $mpd-&gt;song( [$song] );
</pre>
<p>Return an Audio::MPD::Common::Item::Song representing the song number $song. If $song is not supplied, returns the current song.</p> <h3>songid</h3>
<pre>    my $song = $mpd-&gt;songid( [$songid] );
</pre>
<p>Return an Audio::MPD::Common::Item::Song representing the song with id $songid. If $songid is not supplied, returns the current song.</p> <h2>ALTERING MPD SETTINGS</h2> <h3>repeat</h3>
<pre>    $mpd-&gt;repeat( [$repeat] );
</pre>
<p>Set the repeat mode to $repeat (1 or 0). If $repeat is not specified then the repeat mode is toggled.</p> <h3>random</h3>
<pre>    $mpd-&gt;random( [$random] );
</pre>
<p>Set the random mode to $random (1 or 0). If $random is not specified then the random mode is toggled.</p> <h3>fade</h3>
<pre>    $mpd-&gt;fade( [$seconds] );
</pre>
<p>Enable crossfading and set the duration of crossfade between songs. If $seconds is not specified or $seconds is 0, then crossfading is disabled.</p> <h2>CONTROLLING PLAYBACK</h2> <h3>play</h3>
<pre>    $mpd-&gt;play( [$song] );
</pre>
<p>Begin playing playlist at song number $song. If no argument supplied, resume playing.</p> <h3>playid</h3>
<pre>    $mpd-&gt;playid( [$songid] );
</pre>
<p>Begin playing playlist at song ID $songid. If no argument supplied, resume playing.</p> <h3>pause</h3>
<pre>    $mpd-&gt;pause( [$state] );
</pre>
<p>Pause playback. If $state is 0 then the current track is unpaused, if $state is 1 then the current track is paused.</p>
<p>Note that if $state is not given, pause state will be toggled.</p> <h3>stop</h3>
<pre>    $mpd-&gt;stop;
</pre>
<p>Stop playback.</p> <h3>next</h3>
<pre>    $mpd-&gt;next;
</pre>
<p>Play next song in playlist.</p> <h3>prev</h3>
<pre>    $mpd-&gt;prev;
</pre>
<p>Play previous song in playlist.</p> <h3>seek</h3>
<pre>    $mpd-&gt;seek( $time, [$song]);
</pre>
<p>Seek to $time seconds in song number $song. If $song number is not specified then the perl module will try and seek to $time in the current song.</p> <h3>seekid</h3>
<pre>    $mpd-&gt;seekid( $time, $songid );
</pre>
<p>Seek to $time seconds in song ID $songid. If $song number is not specified then the perl module will try and seek to $time in the current song.</p> <h2>SEE ALSO</h2>
<p>You can find more information on the mpd project on its homepage at &lt;http://www.musicpd.org&gt;.wikia.com&gt;.</p>
<p>Original code (2005) by Tue Abrahamsen &quot;&lt;tue.abrahamsen@gmail.com&gt;&quot;, documented in 2006 by Nicholas J. Humfrey &quot;&lt;njh@aelius.com&gt;&quot;.</p>
<p>You can look for information on this module at:</p>
<ul> <li>Search CPAN <p>&lt;http://metacpan.org/release/Audio-MPD&gt;</p> </li> <li>See open / report bugs <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Audio-MPD&gt;</p> </li> <li>Mailing-list <p>&lt;http://groups.google.com/group/audio-mpd&gt;</p> </li> <li>Git repository <p>&lt;http://github.com/jquelin/audio-mpd.git&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Audio-MPD&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Audio-MPD&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
