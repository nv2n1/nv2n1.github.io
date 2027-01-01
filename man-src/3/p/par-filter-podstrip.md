---
title: "PAR::Filter::PodStrip(3)"
name: "par-filter-podstrip"
section: "3"
letter: "p"
url: "/docs/linux/man/3-par-filter-podstrip/"
description: "PAR::Filter::PodStrip – POD-stripping filter"
---

<p>PAR::Filter::PodStrip – POD-stripping filter</p> <h2>SYNOPSIS</h2>
<pre><code>    # transforms $code
    PAR::Filter::PodStrip-&gt;apply(\$code, $filename, $name);</code></pre><h2>DESCRIPTION</h2>
<p>This filter strips away all POD sections, but preserves the original file name and line numbers via the &quot;#line&quot; directive.</p> <h2>SEE ALSO</h2>
<p>PAR::Filter</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p>
<p>You can write to the mailing list at &lt;par@perl.org&gt;, or send an empty mail to &lt;par-subscribe@perl.org&gt; to participate in the discussion. Archives of the mailing list are available at &lt;https://www.mail-archive.com/par@perl.org/&gt; or &lt;https://groups.google.com/g/perl.par&gt;.</p>
<p>Please submit bug reports to &lt;https://github.com/rschupp/PAR-Packer/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2009 Audrey Tang &lt;cpan@audreyt.org&gt;,</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>LICENSE</i>.</p>
