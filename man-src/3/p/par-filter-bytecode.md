---
title: "PAR::Filter::Bytecode(3)"
name: "par-filter-bytecode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-par-filter-bytecode/"
description: "PAR::Filter::Bytecode – Bytecode filter"
---

<p>PAR::Filter::Bytecode – Bytecode filter</p> <h2>SYNOPSIS</h2>
<pre><code>    PAR::Filter::Bytecode-&gt;apply(\$code); # transforms $code</code></pre><h2>DESCRIPTION</h2>
<p><b>This filter is deprecated. The B::Bytecode code has been removed from</b> <b>the newest development series of perl and will not be included in perl</b> <b>5.10 any more. Please have a look at Steve Hay's PAR::Filter::Crypto</b> <b>module if you want to hide your sources.</b></p>
<p>This filter uses B::Bytecode to turn the script into comment-free, architecture-specific Perl bytecode, and uses ByteLoader to load back on execution.</p>
<p>For pp users, please add an extra <b>-M</b> option, like this:</p>

<pre>    pp -f Bytecode -M ByteLoader
</pre>
<p>Otherwise, the implicit dependency on ByteLoader will not be detected.</p> <h2>CAVEATS</h2>
<p>This backend exhibits all bugs listed in B::Bytecode, and then some.</p>
<p>Bytecode support is considered to be extremely fragile on Perl versions earlier than 5.8.1, and is still far from robust (as of this writing).</p>
<p>Bytecode is not supported by perl 5.9 and later.</p> <h2>SEE ALSO</h2>
<p>PAR::Filter, B::Bytecode, ByteLoader</p>
<p>Filter::Crypto, PAR::Filter::Crypto</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p>
<p>You can write to the mailing list at &lt;par@perl.org&gt;, or send an empty mail to &lt;par-subscribe@perl.org&gt; to participate in the discussion. Archives of the mailing list are available at &lt;https://www.mail-archive.com/par@perl.org/&gt; or &lt;https://groups.google.com/g/perl.par&gt;.</p>
<p>Please submit bug reports to &lt;https://github.com/rschupp/PAR-Packer/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2009 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>LICENSE</i>.</p>
