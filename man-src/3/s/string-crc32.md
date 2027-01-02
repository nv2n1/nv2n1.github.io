---
title: "String::CRC32(3)"
name: "string-crc32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-crc32/"
description: "String::CRC32 – Perl interface for cyclic redundancy check generation"
---

<p>String::CRC32 – Perl interface for cyclic redundancy check generation</p> <h2>SYNOPSIS</h2>
<pre><code>    use String::CRC32;
    
    $crc = crc32("some string");
    $crc = crc32("some string", initvalue);
    $somestring = "some string";
    $crc = crc32($somestring);
    printf "%08x\n", $crc;
    open my $fh, '&lt;', 'location/of/some.file' or die $!;
    binmode $fh;
    $crc = crc32($fh);
    close $fh;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>CRC32</b> module calculates CRC sums of 32 bit lengths as integers. It generates the same CRC values as ZMODEM, PKZIP, PICCHECK and many others.</p>
<p>Despite its name, this module is able to compute the checksum of files as well as strings.</p> <h2>EXAMPLES</h2>
<pre>    $crc = crc32(&quot;some string&quot;);
</pre>
<p>results in the same as</p>

<pre>    $crc = crc32(&quot; string&quot;, crc32(&quot;some&quot;));
</pre>
<p>This is useful for subsequent CRC checking of substrings.</p>
<p>You may even check files:</p>

<pre>    open my $fh, '&lt;', 'location/of/some.file' or die $!;
    binmode $fh;
    $crc = crc32($fh);
    close $fh;
</pre>
<p>A init value may also have been supplied in the above example.</p> <h2>AUTHOR</h2>
<p>Soenke J. Peters &lt;peters__perl@opcenter.de&gt;</p>
<p>Current maintainer: LEEJO</p>
<p>Address bug reports and comments to: &lt;https://github.com/leejo/string-crc32/issues&gt;</p> <h2>LICENSE</h2>
<p>CRC algorithm code taken from CRC-32 by Craig Bruce. The module stuff is inspired by a similar perl module called String::CRC by David Sharnoff &amp; Matthew Dillon. Horst Fickenscher told me that it could be useful to supply an init value to the crc checking function and so I included this possibility.</p>
<p>The author of this package disclaims all copyrights and releases it into the public domain.</p>
