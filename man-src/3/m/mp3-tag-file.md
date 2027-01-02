---
title: "MP3::Tag::File(3)"
name: "mp3-tag-file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mp3-tag-file/"
description: "MP3::Tag::File – Module for reading / writing files"
---

<p>MP3::Tag::File – Module for reading / writing files</p> <h2>SYNOPSIS</h2>
<pre><code>  my $mp3 = MP3::Tag-&gt;new($filename);
  ($title, $artist, $no, $album, $year) = $mp3-&gt;parse_filename();</code></pre><p>see MP3::Tag</p><h2>DESCRIPTION</h2>
<p>MP3::Tag::File is designed to be called from the MP3::Tag module.</p>
<p>It offers possibilities to read/write data from files via <b>read()</b>, <b>write()</b>, <b>truncate()</b>, <b>seek()</b>, <b>tell()</b>, <b>open()</b>, <b>close()</b>; one can find the filename via the <b>filename()</b> method.</p>
<dl> 
<dt><b>parse_filename()</b></dt> 
<dd> <pre>  ($title, $artist, $no, $album, $year) = $mp3-&gt;parse_filename($what, $filename);
    </pre> <p><b>parse_filename()</b> tries to extract information about artist, title, track number, album and year from the filename. (For backward compatibility it may be also called by deprecated name <b>read_filename()</b>.)</p> <p>This is likely to fail for a lot of filenames, especially the album will be often wrongly guessed, as the name of the parent directory is taken as album name.</p> <p>$what and $filename are optional. $what maybe title, track, artist, album or year. If $what is defined <b>parse_filename()</b> will return only this element.</p> <p>If $filename is defined this filename will be used and not the real filename which was set by MP3::Tag with &quot;MP3::Tag-&gt;new($filename)&quot;. Otherwise the actual filename is used (subject to configuration variable &quot;decode_encoding_filename&quot;).</p> <p>Following formats will be hopefully recognized:</p> <p>- album name/artist name - song name.mp3</p> <p>- album_name/artist_name-song_name.mp3</p> <p>- album.name/artist.name_song.name.mp3</p> <p>- album name/(artist name) song name.mp3</p> <p>- album name/01. artist name - song name.mp3</p> <p>- album name/artist name - 01 - song.name.mp3</p> <p>If artist or title end in &quot;(NUMBER)&quot; with 4-digit NUMBER, it is considered the year.</p> </dd> 
<dt><b>title()</b></dt> 
<dd> <pre> $title = $mp3-&gt;title($filename);
    </pre> <p>Returns the title, guessed from the filename. See also <b>parse_filename()</b>. (For backward compatibility, can be called by deprecated name <b>song()</b>.)</p> <p>$filename is optional and will be used instead of the real filename if defined.</p> </dd> 
<dt><b>artist()</b></dt> 
<dd> <pre> $artist = $mp3-&gt;artist($filename);
    </pre> <p>Returns the artist name, guessed from the filename. See also <b>parse_filename()</b></p> <p>$filename is optional and will be used instead of the real filename if defined.</p> </dd> 
<dt><b>track()</b></dt> 
<dd> <pre> $track = $mp3-&gt;track($filename);
    </pre> <p>Returns the track number, guessed from the filename. See also <b>parse_filename()</b></p> <p>$filename is optional and will be used instead of the real filename if defined.</p> </dd> 
<dt><b>year()</b></dt> 
<dd> <pre> $year = $mp3-&gt;year($filename);
    </pre> <p>Returns the year, guessed from the filename. See also <b>parse_filename()</b></p> <p>$filename is optional and will be used instead of the real filename if defined.</p> </dd> 
<dt><b>album()</b></dt> 
<dd> <pre> $album = $mp3-&gt;album($filename);
    </pre> <p>Returns the album name, guessed from the filename. See also <b>parse_filename()</b> The album name is guessed from the parent directory, so it is very likely to fail.</p> <p>$filename is optional and will be used instead of the real filename if defined.</p> </dd> 
<dt><b>comment()</b></dt> 
<dd> <pre> $comment = $mp3-&gt;comment($filename);   # Always undef
    </pre> </dd> 
<dt><b>genre()</b></dt> 
<dd> <pre> $genre = $mp3-&gt;genre($filename);       # Always undef
    </pre> </dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 184:</dt> 
<dd>=over without closing =back</dd>
</dl>
