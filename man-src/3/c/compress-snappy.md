---
title: "Compress::Snappy(3)"
name: "compress-snappy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compress-snappy/"
description: "Compress::Snappy – Perl interface to Google's Snappy (de)compressor"
---

<p>Compress::Snappy – Perl interface to Google's Snappy (de)compressor</p> <h2>SYNOPSIS</h2>
<pre><code>    use Compress::Snappy;
    my $dest = compress($source);
    my $dest = decompress($source);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Compress::Snappy&quot; module provides an interface to Google's Snappy (de)compressor.</p>
<p>Snappy does not aim for maximum compression, or compatibility with any other compression library; instead, it aims for very high speeds and reasonable compression. For instance, compared to the fastest mode of zlib, Snappy is an order of magnitude faster for most inputs, but the resulting compressed files are anywhere from 20% to 100% bigger.</p> <h2>FUNCTIONS</h2> <h3>compress</h3>
<pre>    $string = compress($buffer)
</pre>
<p>Compresses the given buffer and returns the resulting string. The input buffer can be either a scalar or a scalar reference.</p> <h3>decompress</h3> <h3>uncompress</h3>
<pre>    $string = decompress($buffer)
</pre>
<p>Decompresses the given buffer and returns the resulting string. The input buffer can be either a scalar or a scalar reference.</p>
<p>On error (in case of corrupted data) undef is returned.</p> <h2>PERFORMANCE</h2>
<p>This distribution contains a benchmarking script which compares several compression modules available on CPAN. These are the results on a MacBook 2GHz Core 2 Duo (64-bit) with Perl 5.14.2:</p>

<pre>    Compressible data (10 KiB) - compression
    ----------------------------------------
    Compress::LZ4::compress     183794/s  1795 MiB/s  1.152%
    Compress::Snappy::compress  122496/s  1196 MiB/s  5.332%
    Compress::LZF::compress      44383/s   433 MiB/s  1.865%
    Compress::Zlib::compress      2765/s    27 MiB/s  1.201%
    Compress::Bzip2::compress      110/s     1 MiB/s  2.070%
    Compressible data (10 KiB) - decompression
    ------------------------------------------
    Compress::LZ4::decompress     546133/s  5333 MiB/s
    Compress::Snappy::decompress  175363/s  1713 MiB/s
    Compress::LZF::decompress     135244/s  1321 MiB/s
    Compress::Bzip2::decompress     6352/s    62 MiB/s
    Compress::Zlib::uncompress      5440/s    53 MiB/s
    Uncompressible data (10 KiB) - compression
    ------------------------------------------
    Compress::LZ4::compress     763738/s  7458 MiB/s  107.463%
    Compress::Snappy::compress  552269/s  5393 MiB/s  100.000%
    Compress::LZF::compress     532919/s  5204 MiB/s  101.493%
    Compress::Bzip2::compress    15424/s   151 MiB/s  185.075%
    Compress::Zlib::compress      4325/s    42 MiB/s  105.970%
    Uncompressible data (10 KiB) - decompression
    --------------------------------------------
    Compress::LZF::decompress     2583577/s  25230 MiB/s
    Compress::LZ4::decompress     2383127/s  23273 MiB/s
    Compress::Snappy::decompress  2068002/s  20195 MiB/s
    Compress::Bzip2::decompress     48650/s    475 MiB/s
    Compress::Zlib::uncompress       6342/s     62 MiB/s
</pre> <h2>SEE ALSO</h2>
<p>&lt;http://google.github.io/snappy/&gt;</p>
<p>&lt;https://github.com/zeevt/csnappy&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2011 gray &lt;gray at cpan.org&gt;, all rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>gray, &lt;gray at cpan.org&gt;</p>
