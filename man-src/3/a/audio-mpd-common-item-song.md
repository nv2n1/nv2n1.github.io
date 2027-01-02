---
title: "Audio::MPD::Common::Item::Song(3)"
name: "audio-mpd-common-item-song"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-mpd-common-item-song/"
description: "Audio::MPD::Common::Item::Song – a song object with some audio tags"
---

<p>Audio::MPD::Common::Item::Song – a song object with some audio tags</p> <h2>VERSION</h2>
<p>version 2.003</p> <h2>DESCRIPTION</h2>
<p>Audio::MPD::Common::Item::Song is more a placeholder with some attributes. Those attributes are taken from the song tags, so some of them can be empty depending on the file.</p>
<p>The constructor should only be called by Audio::MPD::Common::Item's constructor.</p> <h2>ATTRIBUTES</h2> <h3>album</h3>
<p>Album of the song. (format code: %d)</p> <h3>artist</h3>
<p>Artist of the song. (format code: %a)</p> <h3>albumartist</h3>
<p>Artist of the album. (format code: %A)</p> <h3>composer</h3>
<p>Song composer. (format code: %C)</p> <h3>date</h3>
<p>Last modification date of the song. (format code: %M)</p> <h3>disc</h3>
<p>Disc number of the album. This is a string to allow tags such as &quot;1/2&quot;. (format code: %D)</p> <h3>file</h3>
<p>Path to the song. Only attribute which will always be defined. (format code: %f)</p> <h3>genre</h3>
<p>Genre of the song. (format code: %g)</p> <h3>id</h3>
<p>Id of the song in MPD's database. (format code: %i)</p> <h3>last_modified</h3>
<p>Last time the song was modified. (format code: %m)</p> <h3>name</h3>
<p>Name of the song (for http streams). (format code: %N)</p> <h3>performer</h3>
<p>Song performer. (format code: %P)</p> <h3>pos</h3>
<p>Position of the song in the playlist. (format code: %p)</p> <h3>title</h3>
<p>Title of the song. (format code: %t)</p> <h3>track</h3>
<p>Track number of the song. (format code: %n)</p> <h3>time</h3>
<p>Length of the song in seconds. (format code: %l)</p> <h3>added</h3>
<p>Shows when song was added to the database. (format code: %o)</p> <h2>METHODS</h2> <h3>as_string</h3>
<pre>    my $str = $song-&gt;as_string( [$format] );
</pre>
<p>Return a string representing $song. If $format is specified, use it to format the string. Otherwise, the string returned will be:</p>
<dl> 
<dt>either &quot;album = track = artist = title&quot;</dt> 
 
<dt>or &quot;artist = title&quot;</dt> 
 
<dt>or &quot;title&quot;</dt> 
 
<dt>or &quot;file&quot;</dt> 

</dl>
<p>(in this order), depending on the existing tags of the song. The last possibility always exist of course, since it's a path.</p>
<p>This method is also used to automatically stringify the $song.</p>
<p><b>WARNING:</b> the format codes are not yet definitive and may be subject to change!</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
