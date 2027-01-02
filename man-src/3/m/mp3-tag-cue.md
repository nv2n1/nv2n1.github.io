---
title: "MP3::Tag::Cue(3)"
name: "mp3-tag-cue"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mp3-tag-cue/"
description: "MP3::Tag::Cue – Module for parsing .cue files."
---

<p>MP3::Tag::Cue – Module for parsing .cue files.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $db = MP3::Tag::Cue-&gt;new($filename, $track);       # Name of audio file
  my $db = MP3::Tag::Cue-&gt;new_from($record, $track); # Contents of .cue file
  ($title, $artist, $album, $year, $comment, $track) = $db-&gt;parse();</code></pre><p>see MP3::Tag</p><h2>DESCRIPTION</h2>
<p>MP3::Tag::Cue is designed to be called from the MP3::Tag module.</p>
<p>It parses the content of a <i>.cue</i> file.</p>
<p>The <i>.cue</i> file is looked for in the same directory as audio file; one of the following conditions must be satisfied:</p>
<ul> <li>The &quot;audio&quot; file is specified is actually a <i>.cue</i> file;</li> <li>There is exactly one <i>.cue</i> file in the directory of audio file;</li> <li>There is exactly one <i>.cue</i> file in the directory of audio file with basename which is a beginning of the name of audio file.</li> <li>There is exactly one <i>.cue</i> file in the directory of audio file with basename which matches (case-insensitive) a beginning of the name of audio file.</li>
</ul>
<p>If no <i>.cue</i> file is found in the directory of audio file, the same process is repeated once one directory uplevel, with the name of the file's directory used instead of the file name. E.g., with the files like this</p>

<pre>   Foo/bar.cue
   Foo/bar/04.wav
</pre>
<p>audio file <i>Foo/bar/04.wav</i> will be associated with <i>Foo/bar.cue</i>.</p>
<dl> 
<dt><b>parse()</b></dt> 
<dd> <pre>  ($title, $artist, $album, $year, $comment, $track) =
     $db-&gt;parse($what);
    </pre> <p><b>parse_filename()</b> extracts information about artist, title, track number, album and year from the <i>.cue</i> file. $what is optional; it maybe title, track, artist, album, year, genre or comment. If $what is defined <b>parse()</b> will return only this element.</p> <p>Additionally, $what can take values &quot;artist_collection&quot; (returns the value of artist in the whole-disk-info field &quot;PERFORMER&quot;, &quot;songwriter&quot;.</p> </dd> 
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
    </pre> <p>Returns the 'REM COMMENT' entry of the file. (Often not present.)</p> </dd> 
<dt><b>genre()</b></dt> 
<dd> <pre> $genre = $db-&gt;genre($filename);
    </pre> </dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 131:</dt> 
<dd>=over without closing =back</dd>
</dl>
