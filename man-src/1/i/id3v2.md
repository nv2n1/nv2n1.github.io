---

title: "id3v2(1)"
name: "id3v2"
section: "1"
letter: "i"
url: "/docs/linux/man/1-id3v2/"
description: "id3v2 – Adds/Modifies/Removes/Views id3v2 tags, converts/lists id3v1 tags"
---

<p>id3v2 – Adds/Modifies/Removes/Views id3v2 tags, converts/lists id3v1 tags</p> <h2>SYNOPSIS</h2>
<pre><code>id3v2 [ OPTION ] [ FILE ]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-f, --list-frames</b></dt> 
<dd>Display all possible frames for id3v2</dd> 
<dt><b>-L, --list-genres</b></dt> 
<dd>Lists all id3v1 genres</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display version information and exit</dd> 
<dt><b>-l, --list</b></dt> 
<dd>Lists the tag(s) on the file(s)</dd> 
<dt><b>-R, --list-rfc822</b></dt> 
<dd>Lists using an rfc822-style format for output</dd> 
<dt><b>-d, --delete-v2</b></dt> 
<dd>Deletes id3v2 tags</dd> 
<dt><b>-s, --delete-v1</b></dt> 
<dd>Deletes id3v1 tags</dd> 
<dt><b>-D, --delete-all</b></dt> 
<dd>Deletes both id3v1 and id3v2 tags</dd> 
<dt><b>-C, --convert</b></dt> 
<dd>Converts id3v1 tag to id3v2</dd> 
<dt><b>-a, --artist ARTIST</b></dt> 
<dd>Set the artist information</dd> 
<dt><b>-A, --album ALBUM</b></dt> 
<dd>Set the album title information</dd> 
<dt><b>-t, --song SONG</b></dt> 
<dd>Set the song title information</dd> 
<dt><b>-p, --picture FILE</b></dt> 
<dd>Set the front cover image from <i>FILE</i>. The image must be in JPEG, PNG or GIF format; the MIME type is detected automatically from the file contents.</dd> 
<dt><b>-c, --comment DESCRIPTION:COMMENT:LANGUAGE</b></dt> 
<dd>Set the comment information. The argument is split into description, comment and language on unescaped colons; see the <b>NOTE</b> section below</dd> 
<dt><b>-g, --genre num</b></dt> 
<dd>Set the genre number</dd> 
<dt><b>-y, --year num</b></dt> 
<dd>Set the year</dd> 
<dt><b>-T, --track num/num</b></dt> 
<dd>Set the track number/(optional) total tracks  </dd>
</dl> <h2>NOTE</h2>
<p>You can set the value for any id3v2 frame by using '--' and then frame id</p>
<dl> 
<dt>For example:</dt> 
<dd> <p><b>id3v2 --TIT3 Monkey! file.mp3</b></p> </dd> 
<dt>would set the &quot;Subtitle/Description&quot; frame to &quot;Monkey!&quot;.</dt> 

</dl>
<p>Some frames take a colon-separated argument made up of several components: the comment (<b>-c</b>) and unsynchronized lyrics (<b>--USLT</b>) frames use <i>description</i>:<i>text</i>:<i>language</i>, the user-defined text frame (<b>--TXXX</b>) uses <i>description</i>:<i>text</i>, and the terms-of-use frame (<b>--USER</b>) uses <i>language</i>:<i>text</i>. Trailing components are optional. To put a literal colon into a component, escape it as <b>\:</b>. For example,</p>
<p><b>id3v2 -c :ripped\: from CD:eng file.mp3</b></p>
<p>sets the comment text to &quot;ripped: from CD&quot; with an empty description and the language &quot;eng&quot;.</p>

<p><b>id3v2</b> is built on id3lib, which is no longer actively maintained and is limited to ID3 v2.3.0. For ID3 v2.4 support, additional frame types and an actively maintained implementation, consider <b><a href="/docs/linux/man/1-mid3v2/">mid3v2</a></b>(1) from the mutagen project.</p> <h2>STANDARDS</h2>
<p><b>id3v2</b> uses <b>id3lib</b>, which writes ID3 v2.3.0 tags (and ID3 v1.1 tags). Existing ID3 v2.2 and v2.3 tags can be read; ID3 v2.4 is <b>not</b> supported.</p> <h2>ENCODING</h2>
<p>Text given on the command line is interpreted in the encoding of the current locale (see <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)). Each text field is stored in the tag as ISO-8859-1 when its value can be represented in that encoding, and as UTF-16 otherwise; the corresponding text encoding is marked in the tag in both cases.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-id3tag/">id3tag</a>(1), <a href="/docs/linux/man/1-id3info/">id3info</a>(1), <a href="/docs/linux/man/1-id3convert/">id3convert</a>(1), <a href="/docs/linux/man/1-mid3v2/">mid3v2</a>(1)</p> <h2>AUTHOR</h2>
<p><b>id3v2</b> is by myers &lt;myers_carpenter@users.sourceforge.net&gt; with major portions used from id3lib examples. Manual page written for Debian GNU/Linux by Robert Woodcock &lt;rcw@debian.org&gt;.</p>
