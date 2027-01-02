---
title: "MooseX::Clone::Meta::Attribute::Trait::Copy(3)"
name: "moosex-clone-meta-attribute-trait-copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-clone-meta-attribute-trait-copy/"
description: "MooseX::Clone::Meta::Attribute::Trait::Copy – Simple copying of arrays and hashes for MooseX::Clone"
---

<p>MooseX::Clone::Meta::Attribute::Trait::Copy – Simple copying of arrays and hashes for MooseX::Clone</p> <h2>VERSION</h2>
<p>version 0.06</p> <h2>SYNOPSIS</h2>
<pre><code>    has foo =&gt; (
        isa =&gt; "ArrayRef",
        traits =&gt; [qw(Copy)],
    );</code></pre><h2>DESCRIPTION</h2>
<p>Unlike the &quot;Clone&quot; trait, which does deep copying of almost anything, this trait will only do one additional level of copying of arrays and hashes.</p>
<p>This is both simpler and faster when you don't need a real deep copy of the entire structure, and probably more correct.</p> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by XXXX XXX'XX (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
