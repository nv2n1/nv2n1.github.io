---
title: "Pod::Elemental::Transformer::Pod5(3)"
name: "pod-elemental-transformer-pod5"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-transformer-pod5/"
description: "Pod::Elemental::Transformer::Pod5 – the default, minimal semantics of Perl5's pod element hierarchy"
---

<p>Pod::Elemental::Transformer::Pod5 – the default, minimal semantics of Perl5's pod element hierarchy</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>SYNOPSIS</h2>
<pre><code>  Pod::Elemental::Transformer::Pod5-&gt;new-&gt;transform_node($pod_elem_document);</code></pre><p>...and that's it.</p><h2>OVERVIEW</h2>
<p>The Pod5 transformer is meant to be used to convert the result of a &quot;stock&quot; Pod::Elemental::Document into something simpler to work with. It assumes that the document conforms more or less to the convetions laid out in perlpod and perlpodspec. It is not very strict, and makes very few assumptions, described here:</p>
<ul> <li>=begin/=end and =for enclose or produce regions within the document</li> <li>regions are associated with format names; format names that begin with a colon enclose more pod-like content</li> <li>regions nest strictly; all inner regions must end before outer regions</li> <li>paragraphs in non-pod regions are &quot;data&quot; paragraphs</li> <li>non-data paragraphs that start with spaces are &quot;verbatim&quot; paragraphs</li> <li>groups of data or verbatim paragraphs can be consolidated</li>
</ul>
<p>Further, all elements are replaced with equivalent elements that perform the Pod::Elemental::Autoblank role, so all &quot;blank&quot; events can be removed form the tree and ignored.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>CONFIGURATION</h2>
<p>None. For now, it just does the same thing every time with no configuration or options.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
