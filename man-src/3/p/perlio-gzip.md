---
title: "PerlIO::gzip(3)"
name: "perlio-gzip"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlio-gzip/"
description: "PerlIO::gzip – Perl extension to provide a PerlIO layer to gzip/gunzip"
---

<p>PerlIO::gzip – Perl extension to provide a PerlIO layer to gzip/gunzip</p> <h2>SYNOPSIS</h2>
<pre><code>  use PerlIO::gzip;
  open FOO, "&lt;:gzip", "file.gz" or die $!;
  print while &lt;FOO&gt;; # And it will be uncompressed...
  binmode FOO, ":gzip(none)" # Starts reading deflate stream from here on</code></pre><h2>DESCRIPTION</h2>
<p>PerlIO::gzip provides a PerlIO layer that manipulates files in the format used by the &quot;gzip&quot; program. Compression and Decompression are implemented, but not together. If you attempt to open a file for reading and writing the open will fail.</p> <h2>EXPORT</h2>
<p>PerlIO::gzip exports no subroutines or symbols, just a perl layer &quot;gzip&quot;</p> <h2>LAYER ARGUMENTS</h2>
<p>The &quot;gzip&quot; layer takes a comma separated list of arguments. 4 exclusive options choose the header checking mode:</p>
<dl> 
<dt>gzip</dt> 
<dd>The default. Expects a standard gzip file header for reading, writes a standard gzip file header.</dd> 
<dt>none</dt> 
<dd>Expects or writes no file header; assumes the file handle is immediately a deflate stream (eg as would be found inside a &quot;zip&quot; file)</dd> 
<dt>auto</dt> 
<dd>Potentially dangerous. If the first two bytes match the &quot;gzip&quot; header &quot;\x1f\x8b&quot; then a gzip header is assumed (and checked) else a deflate stream is assumed. No different from gzip on writing.</dd> 
<dt>autopop</dt> 
<dd>Potentially dangerous. If the first two bytes match the &quot;gzip&quot; header &quot;\x1f\x8b&quot; then a gzip header is assumed (and checked) else the layer is silently popped. This results in gzip files being transparently decompressed, other files being treated normally. Of course, this has sides effects such as File::Copy becoming gunzip, and File::Compare comparing the uncompressed contents of files. <p>In autopop mode Opening a handle for writing (or reading and writing) will cause the gzip layer to automatically be popped.</p> </dd>
</dl>
<p>Optionally you can add this flag:</p>
<dl> 
<dt>lazy</dt> 
<dd>For reading, defer header checking until the first read. For writing, don't write a header until the first buffer empty of compressed data to disk. (and don't write anything at all if no data was written to the handle) <p>By default, gzip header checking is done before the &quot;open&quot; (or &quot;binmode&quot;) returns, so if an error is detected in the gzip header the &quot;open&quot; or &quot;binmode&quot; will fail. However, this will require reading some data, or writing a header. With lazy set on a file opened for reading the check is deferred until the first read so the &quot;open&quot; should always succeed, but any problems with the header will cause an error on read.</p>  <pre>  open FOO, &quot;&lt;:gzip(lazy)&quot;, &quot;file.gz&quot; or die $!; # Dangerous.
  while (&lt;FOO&gt;) {
    print;
  } # Whoa. Bad. You're not distinguishing between errors and EOF.
    </pre> <p>If you're not careful you won't spot the errors - like the example above you'll think you got end of file.</p> <p>lazy is ignored if you are in autopop mode.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Nicholas Clark, &lt;nwc10+perlio-gzip@colon.colondot.net&gt;</p> <h2>SEE ALSO</h2>
<p>perl, gzip, rfc 1952 &lt;http://www.ietf.org/rfc/rfc1952.txt&gt; (the gzip file format specification), rfc 1951 &lt;http://www.ietf.org/rfc/rfc1951.txt&gt; (DEFLATE compressed data format specification)</p>
