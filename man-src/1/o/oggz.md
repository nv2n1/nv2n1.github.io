---

title: "oggz(1)"
name: "oggz"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz/"
description: "oggz – inspect and manipulate Ogg multimedia files"
---

<p>oggz – inspect and manipulate Ogg multimedia files</p>
 <h2>SYNOPSIS</h2>
<pre><code>oggzhelp command command args</code></pre><h2>Description</h2>
<p><b>oggz</b> is a suite of tools for manipulating Ogg multimedia files. It supports multiplexed files conformant with RFC3533. Oggz can parse headers for CELT, CMML, Dirac, FLAC, Kate, Opus, PCM, Speex, Theora, Vorbis and VP8, and can read and write Ogg Skeleton logical bitstreams.</p>
 <h2>Commands</h2>
<dl> 
<dt> •</dt> 
<dd><b>help</b>Display help for a specific subcommand (eg. &quot;oggz help chop&quot;)</dd>
</dl> <h3>Reporting</h3>
<dl> 
<dt> •</dt> 
<dd><b>diff</b>Hexdump the packets of two Ogg files and output differences.</dd> 
<dt> •</dt> 
<dd><b>dump</b>Hexdump packets of an Ogg file, or revert an Ogg file from such a hexdump.</dd> 
<dt> •</dt> 
<dd><b>info</b>Display information about one or more Ogg files and their bitstreams.</dd> 
<dt> •</dt> 
<dd><b>scan</b>Scan an Ogg file and output characteristic landmarks.</dd> 
<dt> •</dt> 
<dd><b>validate</b>Validate the Ogg framing of one or more files.</dd>
</dl> <h3>Extraction</h3>
<dl> 
<dt> •</dt> 
<dd><b>rip</b>Extract one or more logical bitstreams from an Ogg file.</dd>
</dl> <h3>Editing</h3>
<dl> 
<dt> •</dt> 
<dd><b>chop</b>Extract the part of an Ogg file between given start and/or end times.</dd> 
<dt> •</dt> 
<dd><b>comment</b>List or edit comments in an Ogg file. <b>merge</b>Merge Ogg files together, interleaving pages in order of presentation time.<b>sort</b>Sort the pages of an Ogg file in order of presentation time.</dd>
</dl> <h2>Options</h2>
<p><b>oggz</b> accepts the following options:</p>
 <h3>Miscellaneous options</h3>
<dl> 
<dt>-h, --help</dt> 
<dd>Display usage information and exit.</dd> 
<dt>-v, --version</dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Conrad Parker July 9, 2008;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 Annodex Association</p>
 <h2>SEE ALSO</h2>
<p><b>ogginfo</b><b>(1)</b> <b>hogg</b><b>(1)</b></p>
