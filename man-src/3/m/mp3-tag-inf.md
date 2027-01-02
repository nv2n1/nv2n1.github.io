---
title: "MP3::Tag::Inf(3)"
name: "mp3-tag-inf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mp3-tag-inf/"
description: "MP3::Tag::Inf – Module for parsing .inf files associated with music tracks."
---

<p>MP3::Tag::Inf – Module for parsing .inf files associated with music tracks.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $mp3inf = MP3::Tag::Inf-&gt;new($filename);   # Name of MP3 or .INF file
                                                # or an MP3::Tag::File object
  ($title, $artist, $album, $year, $comment, $track) = $mp3inf-&gt;parse();</code></pre><p>see MP3::Tag</p><h2>DESCRIPTION</h2>
<p>MP3::Tag::Inf is designed to be called from the MP3::Tag module.</p>
<p>It parses the content of <i>.inf</i> file (created, e.g., by cdda2wav).</p>
<dl> 
<dt><b>parse()</b></dt> 
<dd> <pre>  ($title, $artist, $album, $year, $comment, $track) =
     $mp3inf-&gt;parse($what);
    </pre> <p><b>parse_filename()</b> extracts information about artist, title, track number, album and year from the <i>.inf</i> file. $what is optional; it maybe title, track, artist, album, year or comment. If $what is defined <b>parse()</b> will return only this element.</p> <p>As a side effect of this call, $mp3inf-&gt;{info} is set to the hash reference with the content of particular elements of the <i>.inf</i> file. Typically present are the following fields:</p>  <pre>  CDINDEX_DISCID
  CDDB_DISCID
  MCN
  ISRC
  Albumperformer
  Performer
  Albumtitle
  Tracktitle
  Tracknumber
  Trackstart
  Tracklength
  Pre-emphasis
  Channels
  Copy_permitted
  Endianess
  Index
    </pre> <p>The following fields are also recognized:</p>  <pre>  Year
  Trackcomment
    </pre> </dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 30:</dt> 
<dd>=over without closing =back</dd>
</dl>
