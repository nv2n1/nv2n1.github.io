---
title: "PerlIO::utf8_strict(3)"
name: "perlio-utf8_strict"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlio-utf8_strict/"
description: "PerlIO::utf8_strict – Fast and correct UTF-8 IO"
---

<p>PerlIO::utf8_strict – Fast and correct UTF-8 IO</p> <h2>VERSION</h2>
<p>version 0.010</p> <h2>SYNOPSIS</h2>
<pre><code> open my $fh, '&lt;:utf8_strict', $filename;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a fast and correct UTF-8 PerlIO layer. Unlike perl's default &quot;:utf8&quot; layer it checks the input for correctness.</p> <h2>LAYER ARGUMENTS</h2>
<dl> 
<dt>allow_noncharacters</dt> 
 
<dt>allow_surrogates</dt> 

</dl> <h2>EXPORT</h2>
<p>PerlIO::utf8_strict exports no subroutines or symbols, just a perl layer &quot;utf8_strict&quot;</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Can't decode ill-formed UTF-8 octet sequence &lt;%s&gt;</dt> 
<dd>(F) Encountered an ill-formed UTF-8 octet sequence. &lt;%s&gt; contains a hexadecimal representation of the maximal subpart of the ill-formed subsequence.</dd> 
<dt>Can't interchange noncharacter code point U+%.4X</dt> 
<dd>(F) Noncharacters is permanently reserved for internal use and that should never be interchanged. Noncharacters consist of the values U+nFFFE and U+nFFFF (where n is from 0 to 10^16) and the values U+FDD0..U+FDEF.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Leon Timmermans &lt;leont@cpan.org&gt;</li> <li>Christian Hansen &lt;chansen@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Leon Timmermans, Christian Hansen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
