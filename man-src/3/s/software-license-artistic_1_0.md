---
title: "Software::License::Artistic_1_0(3)"
name: "software-license-artistic_1_0"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-license-artistic_1_0/"
description: "Software::License::Artistic_1_0 – The Artistic License"
---

<p>Software::License::Artistic_1_0 – The Artistic License</p> <h2>VERSION</h2>
<p>version 0.104007</p> <h2>PERL VERSION</h2>
<p>This module is part of CPAN toolchain, or is treated as such. As such, it follows the agreement of the Perl Toolchain Gang to require no newer version of perl than one released in the last ten years. This version may change by agreement of the Toolchain Gang, but for now is governed by the Lancaster Consensus &lt;https://github.com/Perl-Toolchain-Gang/toolchain-site/blob/master/lancaster-consensus.md&gt; of 2013 and the Lyon Amendment of 2023 (described at the linked-to document).</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>OPTIONS</h2>
<p>The Artistic License 1.0 has a sometimes-omitted &quot;aggregation clause&quot; which reads:</p>

<pre>  8. The name of the Copyright Holder may not be used to endorse or promote
  products derived from this software without specific prior written
  permission.
</pre>
<p>By default, this clause will be included. To disable it, include the following pair when instantiating the license:</p>

<pre>  aggregation_clause =&gt; 0
</pre> <h2>METHODS</h2> <h3>aggregation_clause</h3>
<p>This method returns whether the aggregation clause is allowed on this instance. By default this method returns true on instances and dies on the class.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
