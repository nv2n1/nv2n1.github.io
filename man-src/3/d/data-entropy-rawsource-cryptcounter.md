---
title: "Data::Entropy::RawSource::CryptCounter(3)"
name: "data-entropy-rawsource-cryptcounter"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-entropy-rawsource-cryptcounter/"
description: "Data::Entropy::RawSource::CryptCounter – counter mode of block cipher as I/O handle"
---

<p>Data::Entropy::RawSource::CryptCounter – counter mode of block cipher as I/O handle</p> <h2>SYNOPSIS</h2>
<pre><code>        use Data::Entropy::RawSource::CryptCounter;
        my $rawsrc = Data::Entropy::RawSource::CryptCounter
                        -&gt;new(Crypt::Rijndael-&gt;new($key));
        $c = $rawsrc-&gt;getc;
        # and the rest of the I/O handle interface</code></pre><h2>DESCRIPTION</h2>
<p>This class provides an I/O handle connected to a virtual file which contains the output of a block cipher in counter mode. This makes a good source of pseudorandom bits. The handle implements a substantial subset of the interfaces described in IO::Handle and IO::Seekable.</p>
<p>For use as a general entropy source, it is recommended to wrap an object of this class using &quot;Data::Entropy::Source&quot;, which provides methods to extract entropy in more convenient forms than mere octets.</p>
<p>The amount of entropy the virtual file actually contains is only the amount that is in the key, which is at most the length of the key. It superficially appears to be much more than this, if (and to the extent that) the block cipher is secure. This technique is not suitable for all problems, and requires a careful choice of block cipher and keying method. Applications requiring true entropy should generate it (see Data::Entropy::RawSource::Local).</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>Data::Entropy::RawSource::CryptCounter-&gt;new(KEYED_CIPHER)</dt> 
<dd>KEYED_CIPHER must be a cipher object supporting the standard &quot;blocksize&quot; and &quot;encrypt&quot; methods. For example, an instance of &quot;Crypt::Rijndael&quot; (with the default &quot;MODE_ECB&quot;) would be appropriate. A handle object is created and returned which refers to a virtual file containing the output of the cipher's counter mode.</dd>
</dl> <h2>METHODS</h2>
<p>A subset of the interfaces described in IO::Handle and IO::Seekable are provided:</p>
<dl> 
<dt>$rawsrc-&gt;read(BUFFER, LENGTH[, OFFSET])</dt> 
 
<dt>$rawsrc-&gt;getc</dt> 
 
<dt>$rawsrc-&gt;ungetc(ORD)</dt> 
 
<dt>$rawsrc-&gt;eof</dt> 
<dd>Buffered reading from the source, as in IO::Handle.</dd> 
<dt>$rawsrc-&gt;sysread(BUFFER, LENGTH[, OFFSET])</dt> 
<dd>Unbuffered reading from the source, as in IO::Handle.</dd> 
<dt>$rawsrc-&gt;close</dt> 
<dd>Does nothing.</dd> 
<dt>$rawsrc-&gt;opened</dt> 
<dd>Retruns true to indicate that the source is available for I/O.</dd> 
<dt>$rawsrc-&gt;clearerr</dt> 
 
<dt>$rawsrc-&gt;error</dt> 
<dd>Error handling, as in IO::Handle.</dd> 
<dt>$rawsrc-&gt;getpos</dt> 
 
<dt>$rawsrc-&gt;setpos(POS)</dt> 
 
<dt>$rawsrc-&gt;tell</dt> 
 
<dt>$rawsrc-&gt;seek(POS, WHENCE)</dt> 
<dd>Move around within the buffered source, as in IO::Seekable.</dd> 
<dt>$rawsrc-&gt;sysseek(POS, WHENCE)</dt> 
<dd>Move around within the unbuffered source, as in IO::Seekable.</dd>
</dl>
<p>The buffered (&quot;read&quot; et al) and unbuffered (&quot;sysread&quot; et al) sets of methods are interchangeable, because no such distinction is made by this class.</p>
<p>&quot;tell&quot;, &quot;seek&quot;, and &quot;sysseek&quot; only work within the first 4 GiB of the virtual file. The file is actually much larger than that: for Rijndael (AES), or any other cipher with a 128-bit block, the file is 2^52 YiB (2^132 B). &quot;getpos&quot; and &quot;setpos&quot; work throughout the file.</p>
<p>Methods to write to the file are unimplemented because the virtual file is fundamentally read-only.</p> <h2>SEE ALSO</h2>
<p>Crypt::Rijndael, Data::Entropy::RawSource::Local, Data::Entropy::Source</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p>
<p>Maintained by Robert Rothenberg &lt;rrwo@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2011, 2025 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
