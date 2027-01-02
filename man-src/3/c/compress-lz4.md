---
title: "Compress::LZ4(3)"
name: "compress-lz4"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compress-lz4/"
description: "Compress::LZ4 – Perl interface to the LZ4 (de)compressor"
---

<p>Compress::LZ4 – Perl interface to the LZ4 (de)compressor</p> <h2>SYNOPSIS</h2>
<pre><code>    use Compress::LZ4;
    my $compressed = compress($bytes);
    my $decompressed = decompress($compressed);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Compress::LZ4&quot; module provides an interface to the LZ4 (de)compressor.</p> <h2>FUNCTIONS</h2> <h3>compress</h3>
<pre>    $compressed = compress($bytes [, $level])
</pre>
<p>Compresses the given buffer and returns the resulting bytes. The input buffer can be either a scalar or a scalar reference. The default acceleration level (1) can be changed, with each additional level providing ~3% increase in speed; the compression level will be negatively affected.</p> <h3>compress_hc</h3>
<pre>    $compressed = compress_hc($bytes [, $level])
</pre>
<p>A higher-compression, but slower, version of &quot;compress&quot;. The default compression level (9) can be changed if an optional value (0-16) is given.</p> <h3>decompress</h3> <h3>uncompress</h3>
<pre>    $bytes = decompress($compressed)
</pre>
<p>Decompresses the given buffer and returns the resulting bytes. The input buffer can be either a scalar or a scalar reference.</p>
<p>On error (in case of corrupted data) undef is returned.</p> <h2>COMPATIBILITY</h2>
<p>This library does not produce output that is compatible with the official frame format. Because LZ4 did not define a container format until long after it was released, many bindings, including this one, prepend the original data size to the compressed data as a little-endian 4-byte integer.</p>
<p>If you are dealing with raw data from an external source that does not format the data this way, you need to use the following functions:</p> <h3>lz4_compress</h3> <h3>lz4_compress_hc</h3>
<p>Same as &quot;compress&quot;/&quot;compress_hc&quot; but does not add the length header.</p> <h3>lz4_decompress</h3> <h3>lz4_uncompress</h3>
<pre>    $bytes = decompress($compressed, $original_data_size)
</pre>
<p>Same as &quot;decompress&quot;/&quot;uncompress&quot; but also requires the original data size to be given.</p> <h2>PERFORMANCE</h2>
<p>This distribution contains a benchmarking script which compares several modules available on CPAN. These are the results on a MacBook 2.6GHz Core i5 (64-bit) with Perl 5.24.1:</p>

<pre>    Compressible data (10 KiB) - compression
    ----------------------------------------
    Compress::LZ4::compress 8   670690/s  6550 MiB/s  1.152%
    Compress::LZ4::compress     649176/s  6340 MiB/s  1.152%
    Compress::Snappy::compress  367492/s  3589 MiB/s  5.332%
    Compress::LZF::compress     127765/s  1248 MiB/s  1.865%
    Compress::LZ4::compress_hc   84620/s   826 MiB/s  1.152%
    Compress::Zlib::compress     15514/s   152 MiB/s  1.201%
    Compress::Bzip2::compress      246/s     2 MiB/s  2.070%
    Compressible data (10 KiB) - decompression
    ------------------------------------------
    Compress::LZF::decompress     1262620/s  12330 MiB/s
    Compress::LZ4::decompress      819200/s   8000 MiB/s
    Compress::Snappy::decompress   619934/s   6054 MiB/s
    Compress::Zlib::uncompress      65163/s    636 MiB/s
    Compress::Bzip2::decompress     12679/s    124 MiB/s
    Uncompressible data (10 KiB) - compression
    ------------------------------------------
    Compress::LZ4::compress 8   2102098/s  20528 MiB/s  109.231%
    Compress::LZ4::compress     1854792/s  18113 MiB/s  109.231%
    Compress::Snappy::compress  1619124/s  15812 MiB/s  104.615%
    Compress::LZF::compress     1349269/s  13176 MiB/s  101.538%
    Compress::LZ4::compress_hc    96376/s    941 MiB/s  109.231%
    Compress::Zlib::compress      66370/s    648 MiB/s  112.308%
    Compress::Bzip2::compress     54098/s    528 MiB/s  201.538%
    Uncompressible data (10 KiB) - decompression
    --------------------------------------------
    Compress::LZF::decompress     5004566/s  48873 MiB/s
    Compress::LZ4::decompress     4915199/s  48000 MiB/s
    Compress::Snappy::decompress  4906438/s  47914 MiB/s
    Compress::Zlib::uncompress     355071/s   3467 MiB/s
    Compress::Bzip2::decompress    175812/s   1717 MiB/s
</pre> <h2>SEE ALSO</h2>
<p>&lt;http://lz4.org/&gt;</p> <h2>REQUESTS AND BUGS</h2>
<p>Please report any bugs or feature requests to &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Compress-LZ4&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Compress::LZ4
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub Source Repository <p>&lt;https://github.com/gray/compress-lz4&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Compress-LZ4&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Compress-LZ4&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/Public/Dist/Display.html?Name=Compress-LZ4&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Compress-LZ4/&gt;</p> </li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012-2017 gray &lt;gray at cpan.org&gt;, all rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>gray, &lt;gray at cpan.org&gt;</p>
