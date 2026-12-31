---

title: "sndfile-metadata-get(1)"
name: "sndfile-metadata-get"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndfile-metadata-get/"
description: "sndfile-metadata-get, sndfile-metadata-set – get or set metadata in a sound file"
---

<p><code>sndfile-metadata-get</code>, <code>sndfile-metadata-set</code> – get or set metadata in a sound file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sndfile-metadata-get</code></td> <td>[<var>options</var>] <var>file</var></td> </tr>
</table><table> <tr> <td><code>sndfile-metadata-set</code></td> <td>[<var>options</var>] <var>file</var></td> </tr>
</table><table> <tr> <td><code>sndfile-metadata-set</code></td> <td>[<var>options</var>] <var>input</var> <var>output</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sndfile-metadata-get</code> displays bext and string metadata stored in an audio file. The following options specify what to print.</p>

<dl> 
<dt><code>--all</code></dt> 
<dd>all metadata</dd> 
<dt><code>--bext-description</code></dt> 
<dd>description</dd> 
<dt><code>--bext-originator</code></dt> 
<dd>originator info</dd> 
<dt><code>--bext-orig-ref</code></dt> 
<dd>originator reference</dd> 
<dt><code>--bext-umid</code></dt> 
<dd>Unique Material Identifier</dd> 
<dt><code>--bext-orig-date</code></dt> 
<dd>origination date</dd> 
<dt><code>--bext-orig-time</code></dt> 
<dd>origination time</dd> 
<dt><code>--bext-coding-hist</code></dt> 
<dd>coding history</dd> 
<dt><code>--str-title</code></dt> 
<dd>title</dd> 
<dt><code>--str-copyright</code></dt> 
<dd>copyright</dd> 
<dt><code>--str-artist</code></dt> 
<dd>artist</dd> 
<dt><code>--str-comment</code></dt> 
<dd>comment</dd> 
<dt><code>--str-date</code></dt> 
<dd>creation date</dd> 
<dt><code>--str-album</code></dt> 
<dd>album</dd> 
<dt><code>--str-license</code></dt> 
<dd>license</dd>
</dl>
<p><code>sndfile-metadata-set</code> sets bext and string metadata in an audio file if the format supports it. If the file does not contain a BEXT chunk to be modified, the second synopsis must be used, where another output file capable of storing the metadata is created. This file is overwritten if it already exists. The following options take an argument specifying the metadata:</p>

<dl> 
<dt><code>--bext-description</code></dt> 
<dd>description</dd> 
<dt><code>--bext-originator</code></dt> 
<dd>originator</dd> 
<dt><code>--bext-orig-ref</code></dt> 
<dd>originator reference</dd> 
<dt><code>--bext-umid</code></dt> 
<dd>Unique Material Identifier</dd> 
<dt><code>--bext-orig-date</code></dt> 
<dd>origination date</dd> 
<dt><code>--bext-orig-time</code></dt> 
<dd>origination time</dd> 
<dt><code>--bext-coding-hist</code></dt> 
<dd>coding history</dd> 
<dt><code>--bext-time-raf</code></dt> 
<dd>time reference</dd> 
<dt><code>--str-comment</code></dt> 
<dd>comment</dd> 
<dt><code>--str-title</code></dt> 
<dd>title</dd> 
<dt><code>--str-copyright</code></dt> 
<dd>copyright</dd> 
<dt><code>--str-artist</code></dt> 
<dd>artist</dd> 
<dt><code>--str-date</code></dt> 
<dd>date</dd> 
<dt><code>--str-album</code></dt> 
<dd>album</dd> 
<dt><code>--str-license</code></dt> 
<dd>license</dd>
</dl>
<p>The following options take no argument:</p>

<dl> 
<dt><code>--bext-auto-time-date</code></dt> 
<dd>Set the BEXT time and date to current.</dd> 
<dt><code>--bext-auto-time</code></dt> 
<dd>Set the BEXT time to current.</dd> 
<dt><code>--bext-auto-date</code></dt> 
<dd>Set the BEXT date to current.</dd> 
<dt><code>--str-auto-date</code></dt> 
<dd>Set the string date to current.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>sndfile-metadata-get</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="http://libsndfile.github.io/libsndfile/">http://libsndfile.github.io/libsndfile/</a> <a href="http://tech.ebu.ch/docs/tech/tech3285.pdf">http://tech.ebu.ch/docs/tech/tech3285.pdf</a></p> <h2>AUTHORS</h2>
<p>Erik de Castro Lopo &lt;<a href="mailto:erikd@mega-nerd.com">erikd@mega-nerd.com</a>&gt;</p>
