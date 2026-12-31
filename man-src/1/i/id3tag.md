---

title: "id3tag(1)"
name: "id3tag"
section: "1"
letter: "i"
url: "/docs/linux/man/1-id3tag/"
description: "id3tag – Tags an mp3 file with id3v1 and/or id3v2 tags."
---

<p>id3tag – Tags an mp3 file with id3v1 and/or id3v2 tags.</p> <h2>SYNOPSIS</h2>
<pre><code>id3tag [ OPTION ]... [ FILE ]...</code></pre><h2>DESCRIPTION</h2>
<p><b>Id3tag</b> will render both types of tag by default. Only the last tag type indicated in the option list will be used. Non- rendered will remain unchanged in the original file. Will also parse and convert Lyrics3 v2.0 frames, but will not render them.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-1, --v1tag</b></dt> 
<dd>Render only the id3v1 tag</dd> 
<dt><b>-2, --v2tag</b></dt> 
<dd>Render only the id3v2 tag</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display version information and exit</dd> 
<dt><b>-a, --artist ARTIST</b></dt> 
<dd>Set the artist information</dd> 
<dt><b>-s, --song SONG</b></dt> 
<dd>Set the song title information</dd> 
<dt><b>-A, --album ALBUM</b></dt> 
<dd>Set the album title information</dd> 
<dt><b>-c, --comment COMMENT</b></dt> 
<dd>Set the comment information</dd> 
<dt><b>-C, --desc DESCRIPTION</b></dt> 
<dd>Set the comment description</dd> 
<dt><b>-g, --genre num</b></dt> 
<dd>Set the genre number</dd> 
<dt><b>-y, --year num</b></dt> 
<dd>Set the year</dd> 
<dt><b>-t, --track num</b></dt> 
<dd>Set the track number</dd> 
<dt><b>-T, --total num</b></dt> 
<dd>Set the total number of tracks on the album  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-id3convert/">id3convert</a>(1), <a href="/docs/linux/man/1-id3info/">id3info</a>(1), <a href="/docs/linux/man/1-id3v2/">id3v2</a>(1)</p> <h2>AUTHOR</h2>
<p><b>id3lib</b> was originally designed and implemented by Dirk Mahoney and is maintained by Scott Thomas Haug &lt;sth2@cs.wustl.edu&gt;. Manual page written for Debian GNU/Linux by Robert Woodcock &lt;rcw@debian.org&gt;.</p>
