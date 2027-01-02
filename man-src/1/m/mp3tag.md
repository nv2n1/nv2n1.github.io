---
title: "mp3tag(1)"
name: "mp3tag"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mp3tag/"
description: "mp3tag – view and manipulate ID3v1 tags."
---

<p>mp3tag – view and manipulate ID3v1 tags.</p> <h2>SYNOPSIS</h2>
<pre><code>mp3tag [ -s song ] [ -a artist ] [ -l album ] [ -y year ] [ -e comment ] [ -k track ] [ -g genre ] [ -r ] file [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>mp3tag</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have one.</p>
<p><b>mp3tag</b> is a program that allows you to both view and manipulate ID3v1 metadata tags. Running the command with just a filename will display the file's current tag. Setting some options will cause the tag to be updated and displayed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b><i> artist</i></dt> 
<dd>Set the artist name to <i>artist</i>. Strings over thirty characters are truncated.</dd> 
<dt><b>-e</b><i> comment</i></dt> 
<dd>Set the comment to <i>comment</i>. Strings over thirty characters are truncated.</dd> 
<dt><b>-g</b><i> genre</i></dt> 
<dd>Set the genre to <i>genre</i>. This is a single integer with a value of 0 to 254 corresponding to the appropriate Winamp compatible genre (use '<b>-g</b> list' to list all supported genres).</dd> 
<dt><b>-k</b><i> track</i></dt> 
<dd>Set the track number to <i>track</i>. This is a single integer with a value of 0 to 255. Specifying this field truncates the comment field to twenty-eight characters, as per the ID3v1.1 standard.</dd> 
<dt><b>-l</b><i> album</i></dt> 
<dd>Set the album name to <i>album</i>. Strings over thirty characters are truncated.</dd> 
<dt><b>-r</b></dt> 
<dd>Merge new tag with any preexisting tag in the file.</dd> 
<dt><b>-s</b><i> song</i></dt> 
<dd>Set the song name to <i>song</i>. Strings over thirty characters are truncated.</dd> 
<dt><b>-y</b><i> year</i></dt> 
<dd>Set the year to <i>year</i>. Strings over four characters are truncated.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Display foo.mp3's current ID3v1 info:</dt> 
<dd> <p><b>mp3tag</b> foo.mp3</p> </dd> 
<dt>Set foo.mp3's artist to 'Bar', and album to 'Baz':</dt> 
<dd> <p><b>mp3tag</b> -a Bar -l Baz foo.mp3</p> </dd> 
<dt>Set foo.mp3's year to 2001, merging it with any tag already present:</dt> 
<dd> <p><b>mp3tag</b> -y 2001 -r foo.mp3</p> </dd>
</dl> <h2>AUTHOR</h2>
<p><b>mp3tag</b> was written by Bram Avontuur &lt;bram@avontuur.org&gt;.</p>
<p>This manual page was written by Brian Boucheron &lt;brian@boucheron.org&gt;, for the Debian GNU/Linux distribution (but may be used by others).</p> <h2>SEE ALSO</h2>
<p>More info on ID3v1 can be found at &lt;http://www.id3.org/id3v1.html&gt;.</p>
