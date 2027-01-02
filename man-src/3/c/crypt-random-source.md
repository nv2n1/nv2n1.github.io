---
title: "Crypt::Random::Source(3)"
name: "crypt-random-source"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-random-source/"
description: "Crypt::Random::Source – Get weak or strong random data from pluggable sources"
---

<p>Crypt::Random::Source – Get weak or strong random data from pluggable sources</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>    use Crypt::Random::Source qw(get_strong);
    # get 10 cryptographically strong random bytes from an available source
    my $bytes = get_strong(10);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides implementations for a number of byte oriented sources of random data.</p>
<p>See Crypt::Random::Source::Factory for a more powerful way to locate sources, and the various sources for specific implementations.</p> <h2>EXPORTS</h2>
<dl> 
<dt>get</dt> 
 
<dt>get_weak</dt> 
 
<dt>get_strong</dt> 
<dd>These functions delegate to a source chosen by an instance of Crypt::Random::Source::Factory, calling get</dd>
</dl> <h2>CAVEATS</h2>
<p>In versions prior to 0.13, &quot;rand&quot; could be used as a result of calling &quot;get_weak&quot;, or &quot;get&quot;, if no random device was available. This implies that not explicitly asking for &quot;get_strong&quot; on a non POSIX operating system (e.g. Win32 without the Win32 backend) could have resulted in non cryptographically random data.</p>
<p>Relatedly, the characterization of &quot;urandom&quot; as a weak source of randomness is also largely a misconception, see &lt;https://www.2uo.de/myths-about-urandom/&gt; for example.</p> <h2>SEE ALSO</h2>
<p>Crypt::Random, Crypt::Util</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Crypt-Random-Source&gt; (or bug-Crypt-Random-Source@rt.cpan.org &lt;mailto:bug-Crypt-Random-Source@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>David Pottage &lt;spudsoup@cpan.org&gt;</li> <li>Max Kanat-Alexander &lt;mkanat@es-compy.(none)&gt;</li> <li>Edward Betts &lt;edward@4angle.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
