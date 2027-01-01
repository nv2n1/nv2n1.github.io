---
title: "XMLTV::Gunzip(3)"
name: "xmltv-gunzip"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv-gunzip/"
description: "XMLTV::Gunzip"
---

<pre>    XMLTV::Gunzip - Wrapper to Compress::Zlib or gzip(1)
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use XMLTV::Gunzip;
    my $decompressed = gunzip($gzdata);
    my $fh = gunzip_open('file.gz') or die;
    while (&lt;$fh&gt;) { print }</code></pre><p>Compress::Zlib will be used if installed, otherwise an external gzip will be spawned. gunzip() returns the decompressed data and throws an exception if things go wrong; gunzip_open() returns a filehandle, or undef.</p><h2>AUTHOR</h2>
<p>Ed Avis, ed@membled.com. Distributed as part of the xmltv package.</p> <h2>SEE ALSO</h2>
<p>Compress::Zlib, <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), XMLTV.</p>
