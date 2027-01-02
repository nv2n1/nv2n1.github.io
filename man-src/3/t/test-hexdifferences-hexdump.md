---
title: "Test::HexDifferences::HexDump(3)"
name: "test-hexdifferences-hexdump"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-hexdifferences-hexdump/"
description: "Test::HexDifferences::HexDump – Format binary to hexadecimal strings"
---

<p>Test::HexDifferences::HexDump – Format binary to hexadecimal strings</p> <h2>VERSION</h2>
<p>0.008</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::HexDifferences::HexDump;
    $string = hex_dump(
        $binary,
    );
    $string = hex_dump(
        $binary,
        {
            address =&gt; $start_address,
            format  =&gt; "%a : %4C : %d\n",
        }
    );</code></pre><h3>Format elements</h3><p>Every format element in the format string is starting with % like sprintf.</p><p>If the given format is shorter defined as needed for the data length the remaining data are displayed in default format. If the given format is longer defined as the data length the output will filled with space and it stops before next repetition.</p><p>Data format</p><p>It is not very clever to use little-endian formats for tests. There is a fallback to bytes if multibyte formats can not displayed.</p><pre><code> %C  - unsigned char
 %S  - unsigned 16-bit, endian depends on machine
 %S&lt; - unsigned 16-bit, little-endian
 %S&gt; - unsigned 16-bit, big-endian
 %v  - unsigned 16-bit, little-endian
 %n  - unsigned 16-bit, big-endian
 %L  - unsigned 32-bit, endian depends on machine
 %L&lt; - unsigned 32-bit, little-endian
 %L&gt; - unsigned 32-bit, big-endian
 %V  - unsigned 32-bit, little-endian
 %N  - unsigned 32-bit, big-endian
 %Q  - unsigned 64-bit, endian depends on machine
 %Q&lt; - unsigned 64-bit, little-endian
 %Q&gt; - unsigned 64-bit, big-endian</code></pre><p>"pack" and "unpack" before Perl v5.10 do not allow "&lt;" and "&gt;" to mark the byte order. This is allowed here for all Perl versions.</p><p>"pack" and "unpack" on a 32 bit machine do not allow the "Q" formats. This is allowed here for all machines.</p><p>Address format</p><pre><code> %a  - 16 bit address
 %4a - 16 bit address
 %8a - 32 bit address</code></pre><p>ASCII format</p><p>It can not display all chars. First it must be a printable ASCII char. It can not be anything of space, q{.}, q{'}, q{"} or q{\}. Otherwise q{.} will be printed.</p><pre><code> %d - display ASCII</code></pre><p>Repetition</p><pre><code> %*x - repetition endless
 %1x - repetition 1 time
 %2x - repetition 2 times
 ...</code></pre><p>Special formats</p><pre><code> %\n - ignore \n</code></pre><h3>Default format</h3><p>The default format is:</p><pre><code> "%a : %4C : %d\n"</code></pre><p>or fully written as</p><pre><code> "%a : %4C : %d\n%*x"</code></pre><h3>Complex formats</h3><p>The %...x allows to write mixed formats e.g.</p><pre><code> Format:
  %a : %N %4C : %d\n%1x%
  %a : %n %2C : %d\n%*x
 Input:
    \0x01\0x23\0x45\0x67\0x89\0xAB\0xCD\0xEF
    \0x01\0x23\0x45\0x67
    \0x89\0xAB\0xCD\0xEF
 Output:
    0000 : 01234567 89 AB CD EF : .#-Eg...
    0008 : 0123 45 67 : .#-E
    000C : 89AB CD EF : g...</code></pre><h2>EXAMPLE</h2>
<p>Inside of this Distribution is a directory named example. Run this *.t files.</p> <h2>DESCRIPTION</h2>
<p>This is a formatter for binary data.</p> <h2>SUBROUTINES/METHODS</h2> <h3>subroutine hex_dump</h3>
<pre>    $string = hex_dump(
        $binary,
        {
            address =&gt; $display_start_address,
            format  =&gt; $format_string,
        }
    );
</pre> <h2>DIAGNOSTICS</h2>
<p>nothing</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>nothing</p> <h2>DEPENDENCIES</h2>
<p>Hash::Util</p>
<p>Sub::Exporter</p> <h2>INCOMPATIBILITIES</h2>
<p>none</p> <h2>BUGS AND LIMITATIONS</h2>
<p>none</p> <h2>SEE ALSO</h2>
<p>Test::HexDifferences</p>
<p>Data::Hexdumper inspired by</p> <h2>AUTHOR</h2>
<p>Steffen Winkler</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2012 - 2014, Steffen Winkler &quot;&lt;steffenw at cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
