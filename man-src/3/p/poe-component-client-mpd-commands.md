---
title: "POE::Component::Client::MPD::Commands(3)"
name: "poe-component-client-mpd-commands"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-mpd-commands/"
description: "POE::Component::Client::MPD::Commands – module handling basic mpd commands"
---

<p>POE::Component::Client::MPD::Commands – module handling basic mpd commands</p> <h2>VERSION</h2>
<p>version 2.001</p> <h2>DESCRIPTION</h2>
<p>POE::Component::Client::MPD::Commands is responsible for handling general purpose commands. They are in a dedicated module to achieve easier code maintenance.</p>
<p>To achieve those commands, send the corresponding event to the POCOCM session you created: it will be responsible for dispatching the event where it is needed. Under no circumstance should you call directly subs or methods from this module directly.</p>
<p>Read POCOCM's pod to learn how to deal with answers from those commands.</p>
<p>Following is a list of general purpose events accepted by POCOCM.</p> <h2>CONTROLLING THE SERVER</h2> <h3>version( )</h3>
<p>Return mpd's version number as advertised during connection. Note that mpd returns <b>protocol</b> version when connected. This protocol version can differ from the real mpd version. eg, mpd version 0.13.2 is &quot;speaking&quot; and thus advertising version 0.13.0.</p> <h3>password( $password )</h3>
<p>Sends a connection password to mpd. Used internally on connect, but can be called whenever if you're feeling like it.</p> <h3>kill( )</h3>
<p>Kill the mpd server, and request the pococm to be shutdown.</p> <h3>updatedb( [$path] )</h3>
<p>Force mpd to rescan its collection. If $path (relative to MPD's music directory) is supplied, MPD will only scan it - otherwise, MPD will rescan its whole collection.</p> <h3>urlhandlers( )</h3>
<p>Return an array of supported URL schemes.</p> <h2>HANDLING VOLUME &amp; OUTPUT</h2> <h3>volume( $volume )</h3>
<p>Sets the audio output volume percentage to absolute $volume. If $volume is prefixed by '+' or '-' then the volume is changed relatively by that value.</p> <h3>output_enable( $output )</h3>
<p>Enable the specified audio output. $output is the ID of the audio output.</p> <h3>output_disable( $output )</h3>
<p>Disable the specified audio output. $output is the ID of the audio output.</p> <h2>RETRIEVING INFO FROM CURRENT STATE</h2> <h3>stats( )</h3>
<p>Return an Audio::MPD::Common::Stats object with the current statistics of MPD.</p> <h3>status( )</h3>
<p>Return an Audio::MPD::Common::Status object with the current status of MPD.</p> <h3>current( )</h3>
<p>Return an Audio::MPD::Common::Item::Song representing the song currently playing.</p> <h3>song( [$song] )</h3>
<p>Return an Audio::MPD::Common::Item::Song representing the song number $song. If $song is not supplied, returns the current song.</p> <h3>songid( [$songid] )</h3>
<p>Return an Audio::MPD::Common::Item::Song representing the song id $songid. If $songid is not supplied, returns the current song.</p> <h2>ALTERING MPD SETTINGS</h2> <h3>repeat( [$repeat] )</h3>
<p>Set the repeat mode to $repeat (1 or 0). If $repeat is not specified then the repeat mode is toggled.</p> <h3>fade( [$seconds] )</h3>
<p>Enable crossfading and set the duration of crossfade between songs. If $seconds is not specified or $seconds is 0, then crossfading is disabled.</p> <h3>random( [$random] )</h3>
<p>Set the random mode to $random (1 or 0). If $random is not specified then the random mode is toggled.</p> <h2>CONTROLLING PLAYBACK</h2> <h3>play( [$song] )</h3>
<p>Begin playing playlist at song number $song. If no argument supplied, resume playing.</p> <h3>playid( [$song] )</h3>
<p>Begin playing playlist at song ID $song. If no argument supplied, resume playing.</p> <h3>pause( [$sate] )</h3>
<p>Pause playback. If $state is 0 then the current track is unpaused, if $state is 1 then the current track is paused.</p>
<p>Note that if $state is not given, pause state will be toggled.</p> <h3>stop( )</h3>
<p>Stop playback.</p> <h3>next( )</h3>
<p>Play next song in playlist.</p> <h3>prev( )</h3>
<p>Play previous song in playlist.</p> <h3>seek( $time, [$song] )</h3>
<p>Seek to $time seconds in song number $song. If $song number is not specified then the perl module will try and seek to $time in the current song.</p> <h3>seekid( $time, [$songid] )</h3>
<p>Seek to $time seconds in song ID $songid. If $songid number is not specified then the perl module will try and seek to $time in the current song.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
