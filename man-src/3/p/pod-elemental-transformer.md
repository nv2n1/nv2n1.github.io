---
title: "Pod::Elemental::Transformer(3)"
name: "pod-elemental-transformer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-transformer/"
description: "Pod::Elemental::Transformer – something that transforms a node tree into a new tree"
---

<p>Pod::Elemental::Transformer – something that transforms a node tree into a new tree</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>OVERVIEW</h2>
<p>Pod::Elemental::Transformer is a role to be composed by anything that takes a node and messes around with its contents. This includes transformers to implement Pod dialects, Pod tree nesting strategies, and Pod document rewriters.</p>
<p>A class including this role must implement the following methods:</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>transform_node</h3>
<pre>  my $node = $nester-&gt;transform_node($node);
</pre>
<p>This method alters the given node and returns it. Apart from that, the sky is the limit.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
