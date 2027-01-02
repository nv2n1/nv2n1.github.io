---
title: "Perl::Critic::Community::Utils(3)"
name: "perl-critic-community-utils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-community-utils/"
description: "Perl::Critic::Community::Utils – Utility functions for the Community policy set"
---

<p>Perl::Critic::Community::Utils – Utility functions for the Community policy set</p> <h2>DESCRIPTION</h2>
<p>This module contains utility functions for use in Perl::Critic::Community policies. All functions are exportable on demand.</p> <h2>FUNCTIONS</h2> <h3>is_empty_return</h3>
<pre> my $bool = is_empty_return($elem);
</pre>
<p>Tests whether a PPI::Token::Word &quot;return&quot; element represents an empty &quot;return&quot; statement. This function returns false for return().</p> <h3>is_structural_block</h3>
<pre> my $bool = is_structural_block($elem);
</pre>
<p>Tests whether a PPI::Structure::Block element is structural, and does not introduce a new calling context. This function currently only returns true for blocks in compound statements such as &quot;if&quot; and &quot;foreach&quot;, but may be extended to cover more cases in the future.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic, Perl::Critic::Community</p>
