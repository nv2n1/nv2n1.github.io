---
title: "PAR::Filter::Obfuscate(3)"
name: "par-filter-obfuscate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-par-filter-obfuscate/"
description: "PAR::Filter::Obfuscate – Obfuscating filter"
---

<p>PAR::Filter::Obfuscate – Obfuscating filter</p> <h2>SYNOPSIS</h2>
<pre><code>    PAR::Filter::Obfuscate-&gt;apply(\$code); # transforms $code</code></pre><h2>DESCRIPTION</h2>
<p>This filter uses B::Deobfuscate (available separately from CPAN) to turn the script into comment-free, architecture-independent Perl code with mangled variable names.</p> <h2>CAVEATS</h2>
<p>A harmless message will be displayed during &quot;pp&quot;:</p>

<pre>    /tmp/8ycSoLaSI1 syntax OK
</pre>
<p>Please just ignore it. :-)</p> <h2>SEE ALSO</h2>
<p>PAR::Filter, B::Deobfuscate, PAR::Filter::Crypto</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p>
<p>You can write to the mailing list at &lt;par@perl.org&gt;, or send an empty mail to &lt;par-subscribe@perl.org&gt; to participate in the discussion. Archives of the mailing list are available at &lt;https://www.mail-archive.com/par@perl.org/&gt; or &lt;https://groups.google.com/g/perl.par&gt;.</p>
<p>Please submit bug reports to &lt;https://github.com/rschupp/PAR-Packer/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2009 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>LICENSE</i>.</p>
