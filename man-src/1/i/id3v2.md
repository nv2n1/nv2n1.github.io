---

title: "id3v2(1)"
name: "id3v2"
section: "1"
letter: "i"
url: "/docs/linux/man/1-id3v2/"
description: "id3v2 – Adds/Modifies/Removes/Views id3v2 tags, converts/lists id3v1 tags"
---

<p> id3v2 &#8211; Adds/Modifies/Removes/Views id3v2 tags, converts/lists id3v1 tags</p>
<h2>SYNOPSIS</h2>
<p> <code>id3v2</code> [ <i>OPTION</i> ] [ <i>FILE</i> ] </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h, --help</code></dt>
<dd> Display help and exit</dd>
<dt><code>-f, --list-frames</code></dt>
<dd> Display all possible frames for id3v2</dd>
<dt><code>-L, --list-genres</code></dt>
<dd> Lists all id3v1 genres</dd>
<dt><code>-v, --version</code></dt>
<dd> Display version information and exit</dd>
<dt><code>-l, --list</code></dt>
<dd> Lists the tag(s) on the file(s)</dd>
<dt><code>-R, --list-rfc822</code></dt>
<dd> Lists using an rfc822-style format for output</dd>
<dt><code>-d, --delete-v2</code></dt>
<dd> Deletes id3v2 tags</dd>
<dt><code>-s, --delete-v1</code></dt>
<dd> Deletes id3v1 tags</dd>
<dt><code>-D, --delete-all</code></dt>
<dd>
&nbsp;Deletes both id3v1 and id3v2 tags</dd>
<dt><code>-C, --convert</code></dt>
<dd>
&nbsp;Converts id3v1 tag to id3v2</dd>
<dt><code>-a, --artist ARTIST</code></dt>
<dd> Set the artist information</dd>
<dt><code>-A, --album ALBUM</code></dt>
<dd> Set the album title information</dd>
<dt><code>-t, --song SONG</code></dt>
<dd> Set the song title information</dd>
<dt><code>-c, --comment DESCRIPTION:COMMENT</code></dt>
<dd> Set the comment information</dd>
<dt><code>-g, --genre num</code></dt>
<dd> Set the genre number</dd>
<dt><code>-y, --year num</code></dt>
<dd> Set the year</dd>
<dt><code>-T, --track num/num</code></dt>
<dd> Set the track number/(optional) total tracks </dd>
</dl>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/1-id3tag/">id3tag</a>(1), <a href="/docs/linux/man/1-id3info/">id3info</a>(1), <a href="/docs/linux/man/1-id3convert/">id3convert</a>(1)</p>
<h2>AUTHOR</h2>
<p> <code>id3v2</code> is by myers &lt;myers_carpenter [at] users.sourceforge.net&gt; with major portions used from id3lib examples. Manual page written for Debian GNU/Linux by Robert Woodcock &lt;rcw [at] debian.org&gt;. </p>
