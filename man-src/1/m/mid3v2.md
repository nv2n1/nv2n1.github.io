---

title: "mid3v2(1)"
name: "mid3v2"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mid3v2/"
description: "mid3v2 – audio tag editor similar to 'id3v2'"
---

<p>mid3v2 - audio tag editor similar to 'id3v2'</p> <h2>SYNOPSIS</h2>
<pre><code>mid3v2 [options] filename ...</code></pre><h2>DESCRIPTION</h2>
<p><b>mid3v2</b> is a Mutagen-based replacement for id3lib's id3v2. It supports ID3v2.4 and more frames; it also does not have the numerous bugs that plague id3v2.</p>
<p>This program exists mostly for compatibility with programs that want to tag files using id3v2. For a more usable interface, we recommend Ex Falso.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-q<b>,</b><b> --quiet</b></b></dt> 
<dd>Be quiet: do not mention file operations that perform the user's request. Warnings will still be printed.</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Be verbose: state all operations performed. This is the opposite of --quiet. This is the default.</dd> 
<dt><b>-e<b>,</b><b> --escape</b></b></dt> 
<dd>Enable interpretation of backslash escapes for tag values. Makes it possible to escape the colon-separator in TXXX, WXXX, COMM values like '\:' and insert escape sequences like '\n', '\t' etc.</dd> 
<dt><b>-f<b>,</b><b> --list-frames</b></b></dt> 
<dd>Display all supported ID3v2.3/2.4 frames and their meanings.</dd> 
<dt><b>-L<b>,</b><b> --list-genres</b></b></dt> 
<dd>List all ID3v1 numeric genres. These can be used to set TCON frames, but it is not recommended.</dd> 
<dt><b>-l<b>,</b><b> --list</b></b></dt> 
<dd>List all tags in the files. The output format is <i>not</i> the same as id3v2's; instead, it is easily parsable and readable. Some tags may not have human-readable representations.</dd> 
<dt><b>--list-raw</b></dt> 
<dd>List all tags in the files, in raw format. Although this format is nominally human-readable, it may be very long if the tag contains embedded binary data.</dd> 
<dt><b>-d<i>,</i><b> --delete-v2</b></b></dt> 
<dd>Delete ID3v2 tags.</dd> 
<dt><b>-s<b>,</b><b> --delete-v1</b></b></dt> 
<dd>Delete ID3v1 tags.</dd> 
<dt><b>-D<b>,</b><b> --delete-all</b></b></dt> 
<dd>Delete all ID3 tags.</dd> 
<dt><b>--delete-frames<b>=</b></b><i><b>FRAMES</b></i></dt> 
<dd>Delete specific ID3v2 frames (or groups of frames) from the files. <b>FRAMES</b> is a &quot;,&quot; separated list of frame names e.g. <b>&quot;TPE1,TALB&quot;</b></dd> 
<dt><b>-C<b>,</b><b> --convert</b></b></dt> 
<dd>Convert ID3v1 tags to ID3v2 tags. This will also happen automatically during any editing.</dd> 
<dt><b>-a<b>,</b><b></b></b><i><b>--artist</b><b>=</b></i><b><b>ARTIST</b></b></dt> 
<dd>Set the artist information (TPE1).</dd> 
<dt><b>-A<b>,</b><b></b></b><i><b>--album</b><b>=</b></i><b><b>ALBUM</b></b></dt> 
<dd>Set the album information (TALB).</dd> 
<dt><b>-t<b>,</b><b></b></b><i><b>--song</b><b>=</b></i><b><b>TITLE</b></b></dt> 
<dd>Set the title information (TIT2).</dd> 
<dt><b>-c<b>,</b><b></b></b><i><b>--comment</b><b>=</b></i><b><b>&lt;DESCRIPTION:COMMENT:LANGUAGE&gt;</b></b></dt> 
<dd>Set a comment (COMM). The language and description may be omitted, in which case the language defaults to English, and the description to an empty string.</dd> 
<dt><b>-p<b>,</b><b></b></b><i><b>--picture</b><b>=</b></i><b><b>&lt;FILENAME:DESCRIPTION:IMAGE-TYPE:MIME-TYPE&gt;</b></b></dt> 
<dd>Set the attached picture (APIC). Everything except the filename can be omitted in which case default values will be used.</dd> 
<dt><b>-g<b>,</b><b></b></b><i><b>--genre</b><b>=</b></i><b><b>GENRE</b></b></dt> 
<dd>Set the genre information (TCON).</dd> 
<dt><b>-y<b>,</b><b></b></b><i><b>--year</b><b>=</b></i><b><b>&lt;YYYY&gt;</b>,<b></b></b><i><b> --date</b><b>=</b></i><b><b>&lt;YYYY-[MM-DD]&gt;</b></b></dt> 
<dd>Set the year/date information (TDRC).</dd> 
<dt><b>-T<b>,</b><b></b></b><i><b>--track</b><b>=</b></i><b><b>&lt;NUM/NUM&gt;</b></b></dt> 
<dd>Set the track number (TRCK).</dd>
</dl><p>Any text or URL frame (those beginning with T or W) can be modified or added by prefixing the name of the frame with &quot;--&quot;. For example, <b>--TIT3</b> <b>&quot;Monkey!&quot;</b> will set the TIT3 (subtitle) frame to <b>Monkey!</b>.</p>
<p>The TXXX frame has the format &lt;DESCRIPTION:TEXT&gt;; many TXXX frames may be set in the file as long as they have different keys. To set this key, just separate the text with a colon, e.g. <b>--TXXX &quot;ALBUMARTISTSORT:Examples,</b> <b>The&quot;</b>. The description can be omitted in which case it defaults to an empty string.</p>
<p>The WXXX frame has the same format as TXXX but since URLs usually contain a &quot;:&quot; you have provide a description or enable escaping (-e): <b>--WXXX &quot;desc:http://foo.bar&quot;</b> or <b>-e --WXXX &quot;http\\://foo.bar&quot;</b></p>
<p>The USLT frame has the format &lt;DESCRIPTION:TEXT:LANGUAGE&gt;. The language and description may be omitted, in which case the language defaults to English, and the description to an empty string.</p>
<p>The special POPM frame can be set in a similar way: <b>--POPM</b> <b>&quot;bob@example.com:128:2&quot;</b> to set Bob's rating to 128/255 with 2 plays.</p> <h2>BUGS</h2>
<p>No sanity checking is done on the editing operations you perform, so mid3v2 will happily accept --TSIZ when editing an ID3v2.4 frame. However, it will also automatically throw it out during the next edit operation.</p> <h2>AUTHOR</h2>
<p>Joe Wreschnig is the author of mid3v2, but he doesn't like to admit it.</p>
