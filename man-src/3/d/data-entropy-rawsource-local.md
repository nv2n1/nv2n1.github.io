---
title: "Data::Entropy::RawSource::Local(3)"
name: "data-entropy-rawsource-local"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-entropy-rawsource-local/"
description: "Data::Entropy::RawSource::Local – read randomness from local device"
---

<p>Data::Entropy::RawSource::Local – read randomness from local device</p> <h2>SYNOPSIS</h2>
<pre><code>        use Data::Entropy::RawSource::Local;
        my $rawsrc = Data::Entropy::RawSource::Local-&gt;new;
        $rawsrc-&gt;sysread($c, 1);
        # and the rest of the I/O handle interface</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a constructor to open an I/O handle connected to a local source of random octets. This may be a strong entropy source, depending on the OS, but not every OS has such a facility at all.</p>
<p>There are no actual objects blessed into this class. Only the constructor belongs to this class; it returns &quot;IO::File&quot; objects. For use as a general entropy source, it is recommended to wrap the handle using &quot;Data::Entropy::Source&quot;, which provides methods to extract entropy in more convenient forms than mere octets.</p>
<p>On systems with a blocking <b>/dev/random</b>, such as Linux, the bits generated can be totally unbiased and uncorrelated. Such an entropy stream is suitable for all uses, including security applications. However, the rate of entropy generation is limited, so applications requiring a large amount of apparently-random data might prefer to fake it cryptographically (see Data::Entropy::RawSource::CryptCounter).</p>
<p>On systems where <b>/dev/random</b> does not block, the bits generated are necessarily correlated to some extent, but it should be cryptographically difficult to detect the correlation. Such an entropy source is not suitable for all applications. Some other systems lack <b>/dev/random</b> entirely.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>Data::Entropy::RawSource::Local-&gt;new([FILENAME])</dt> 
<dd>Opens a file handle referring to the randomness device, or &quot;die&quot;s on error. The device opened is <b>/dev/random</b> by default, but this may be overridden by giving a FILENAME argument. <p>The default device name may in the future be different on different OSes, if their equivalent devices are in different places.</p> </dd>
</dl> <h2>METHODS</h2>
<p>There are no actual objects blessed into this class. The constuctor returns &quot;IO::File&quot; objects. See IO::File for the interface. It is recommended to use unbuffered reads (the &quot;sysread&quot; method) rather than buffered reads (the &quot;getc&quot; method et al), to avoid wasting entropy that could be used by another process.</p> <h2>SEE ALSO</h2>
<p>Data::Entropy::RawSource::CryptCounter, Data::Entropy::RawSource::RandomOrg, Data::Entropy::RawSource::RandomnumbersInfo, Data::Entropy::Source, IO::File</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p>
<p>Maintained by Robert Rothenberg &lt;rrwo@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2011, 2025 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
