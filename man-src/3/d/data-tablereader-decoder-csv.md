---
title: "Data::TableReader::Decoder::CSV(3)"
name: "data-tablereader-decoder-csv"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-tablereader-decoder-csv/"
description: "Data::TableReader::Decoder::CSV – Access rows of a comma-delimited text file"
---

<p>Data::TableReader::Decoder::CSV – Access rows of a comma-delimited text file</p> <h2>VERSION</h2>
<p>version 0.021</p> <h2>DESCRIPTION</h2>
<p>This decoder wraps an instance of either Text::CSV or Text::CSV_XS. You may pass your own options via the &quot;parser&quot; attribute, which will override the defaults of this module on a per-field basis.</p>
<p>This module defaults to:</p>

<pre>  parser =&gt; {
    binary =&gt; 1,
    allow_loose_quotes =&gt; 1,
    auto_diag =&gt; 2,
  }
</pre>
<p>This module makes an attempt at automatic unicode support:</p>
<ul> <li>If the stream has a PerlIO <b>encoding()</b> on it, no additional decoding is done.</li> <li>If the stream has a BOM (byte-order mark) for UTF-8 or UTF-16, it adds that encoding with &quot;binmode&quot;.</li> <li>Else, it lets the parser decide. The default Text::CSV parser will automatically upgrade UTF-8 sequences that it finds. (and, you can't disable this without also disabling unicode received from IO layers, which seems like a bug...)</li>
</ul>
<p>Because auto-detection might need to read multiple bytes, it is possible that for non-seekable streams (like pipes, stdin, etc) this may result in an exception. Only un-seekable streams beginning with &quot;\xEF&quot;, &quot;\xFE&quot;, or &quot;\xFF&quot; will have this problem. You can solve this by supplying an encoding layer on the file handle (avoiding detection), setting &quot;autodetect_encoding&quot; to false, buffering the entire input in a scalar and creating a file handle from that (making it seekable), or using a file handle that supports &quot;ungets&quot; like FileHandle::Unget.</p> <h2>ATTRIBUTES</h2> <h3>parser</h3>
<p>An instance of Text::CSV or Text::CSV_XS or compatible, or arguments to pass to the constructor. Constructor arguments are passed to CSV_XS if it is installed, else CSV.</p> <h3>autodetect_encoding</h3>
<p>Whether to look for a byte-order mark on the input.</p> <h3>encoding</h3>
<p>If autodetection is enabled, this will first check for a byte-order mark on the input. Else, or afterward, it will return whatever encoding PerlIO layer is configured on the file handle. Setting this attribute will change the PerlIO layer on the file handle, possibly skipping detection.</p> <h3>iterator</h3>
<pre>  my $iterator= $decoder-&gt;iterator;
</pre>
<p>Return an iterator which returns each row of the table as an arrayref.</p> <h2>AUTHOR</h2>
<p>Michael Conrad &lt;mike@nrdvana.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Michael Conrad.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
