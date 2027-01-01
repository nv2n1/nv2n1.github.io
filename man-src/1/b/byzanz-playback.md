---
title: "byzanz-playback(1)"
name: "byzanz-playback"
section: "1"
letter: "b"
url: "/docs/linux/man/1-byzanz-playback/"
description: "byzanz-playback – Process a byzanz debug recording"
---

<p>byzanz-playback – Process a byzanz debug recording</p> <h2>SYNOPSIS</h2>
<pre><code>byzanz-playback [options] INFILE OUTFILE</code></pre><h2>DESCRIPTION</h2>
<p>Byzanz debug recording can be created by using the extension <i>.byzanz</i>. To convert these recordings into the other formats supported by Byzanz, <b>byzanz-playback</b> can be used. The INFILE must be a byzanz debug file, the OUTFILE is the file to convert it to. Its extension determines the format to be used. See the <b><a href="/docs/linux/man/1-byzanz-record/">byzanz-record</a></b>(1) man page for a list of supported formats and their extensions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show brief help.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-byzanz-record/">byzanz-record</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Byzanz was written by Benjamin Otte &lt;otte@gnome.org&gt;.</p>
<p>This manual page was last updated for version 0.2.1.</p>
