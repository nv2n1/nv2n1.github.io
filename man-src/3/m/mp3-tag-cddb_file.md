---
title: "MP3::Tag::CDDB_File(3)"
name: "mp3-tag-cddb_file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mp3-tag-cddb_file/"
description: "MP3::Tag::CDDB_File – Module for parsing CDDB files."
---

<p>MP3::Tag::CDDB_File – Module for parsing CDDB files.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $db = MP3::Tag::CDDB_File-&gt;new($filename, $track); # Name of audio file
  my $db = MP3::Tag::CDDB_File-&gt;new_from($record, $track); # Contents of CDDB 
  ($title, $artist, $album, $year, $comment, $track) = $db-&gt;parse();</code></pre><p>see MP3::Tag</p><h2>DESCRIPTION</h2>
<p>MP3::Tag::CDDB_File is designed to be called from the MP3::Tag module.</p>
<p>It parses the content of CDDB file.</p>
<p>The file is found in the same directory as audio file; the list of possible file names is taken from the field &quot;cddb_files&quot; if set by MP3::Tag <b>config()</b> method.</p>
<dl> 
<dt><b>parse()</b></dt> 
<dd> <pre>  ($title, $artist, $album, $year, $comment, $track) =
     $db-&gt;parse($what);
    </pre> <p><b>parse_filename()</b> extracts information about artist, title, track number, album and year from the CDDB record. $what is optional; it maybe title, track, artist, album, year, genre or comment. If $what is defined <b>parse()</b> will return only this element.</p> <p>Additionally, $what can take values &quot;artist_collection&quot; (returns the value of artist in the disk-info field DTITLE, but only if author is specified in the track-info field TTITLE), &quot;title_track&quot; (returns the title specifically from track-info field - the &quot;track&quot; may fall back to the info from disk-info field), &quot;comment_collection&quot; (processed EXTD comment), &quot;comment_track&quot; (processed EXTT comment).</p> <p>The returned year and genre is taken from DYEAR, DGENRE, EXTT, EXTD fields; recognized prefixes in the two last fields are YEAR, ID3Y, ID3G. The declarations of this form are stripped from the returned comment.</p> <p>An alternative syntax &quot;Recorded&quot;/&quot;Recorded on&quot;/&quot;Recorded in&quot;/ is also supported; the format of the date recognized by <b>ID3v2::year()</b>, or just a date field without a prefix.</p> </dd> 
<dt><b>title()</b></dt> 
<dd> <pre> $title = $db-&gt;title();
    </pre> <p>Returns the title, obtained from the 'Tracktitle' entry of the file.</p> </dd> 
<dt><b>artist()</b></dt> 
<dd> <pre> $artist = $db-&gt;artist();
    </pre> <p>Returns the artist name, obtained from the 'Performer' or 'Albumperformer' entries (the first which is present) of the file.</p> </dd> 
<dt><b>track()</b></dt> 
<dd> <pre> $track = $db-&gt;track();
    </pre> <p>Returns the track number, stored during object creation, or queried from the parent.</p> </dd> 
<dt><b>year()</b></dt> 
<dd> <pre> $year = $db-&gt;year();
    </pre> <p>Returns the year, obtained from the 'Year' entry of the file. (Often not present.)</p> </dd> 
<dt><b>album()</b></dt> 
<dd> <pre> $album = $db-&gt;album();
    </pre> <p>Returns the album name, obtained from the 'Albumtitle' entry of the file.</p> </dd> 
<dt><b>comment()</b></dt> 
<dd> <pre> $comment = $db-&gt;comment();
    </pre> <p>Returns the 'Trackcomment' entry of the file. (Often not present.)</p> </dd> 
<dt><b>genre()</b></dt> 
<dd> <pre> $genre = $db-&gt;genre($filename);
    </pre> </dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 36:</dt> 
<dd>=over without closing =back</dd>
</dl>
