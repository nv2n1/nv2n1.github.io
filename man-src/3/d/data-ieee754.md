---
title: "Data::IEEE754(3)"
name: "data-ieee754"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ieee754/"
description: "Data::IEEE754 – Pack and unpack big-endian IEEE754 floats and doubles"
---

<p>Data::IEEE754 – Pack and unpack big-endian IEEE754 floats and doubles</p> <h2>VERSION</h2>
<p>version 0.02</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::IEEE754 qw( pack_double_be unpack_double_be );
  my $packed = pack_double_be(3.14);
  my $double = unpack_double_be($packed);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some simple convenience functions for packing and unpacking IEEE 754 floats and doubles.</p>
<p>If you can require Perl 5.10 or greater then this module is pointless. Just use the &quot;d&gt;&quot; and &quot;f&gt;&quot; pack formats instead!</p>
<p>Currently this module only implements big-endian order. Patches to add little-endian order subroutines are welcome.</p> <h2>EXPORTS</h2>
<p>This module optionally exports the following four functions:</p>
<ul> <li>pack_float_be($number)</li> <li>pack_double_be($number)</li> <li>unpack_float_be($binary)</li> <li>unpack_double_be($binary)</li>
</ul> <h2>CREDITS</h2>
<p>The code in this module is more or less copied and pasted from Data::MessagePack's &quot;Data::MessagePack::PP&quot; module. That module was written by Makamaka Hannyaharamitu. The code was then tweaked by Dave Rolsky, so blame him for the bugs.</p> <h2>SUPPORT</h2>
<p>Please submit bugs to the CPAN RT system at http://rt.cpan.org/NoAuth/Bugs.html?Dist=Data-IEEE754 or via email at bug-data-ieee754@rt.cpan.org.</p>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/Data-IEEE754/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by MaxMind, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
