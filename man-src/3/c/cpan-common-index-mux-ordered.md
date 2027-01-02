---
title: "CPAN::Common::Index::Mux::Ordered(3)"
name: "cpan-common-index-mux-ordered"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-common-index-mux-ordered/"
description: "CPAN::Common::Index::Mux::Ordered – Consult indices in order and return the first result"
---

<p>CPAN::Common::Index::Mux::Ordered – Consult indices in order and return the first result</p> <h2>VERSION</h2>
<p>version 0.010</p> <h2>SYNOPSIS</h2>
<pre><code>    use CPAN::Common::Index::Mux::Ordered;
    use Data::Dumper;
    $index = CPAN::Common::Index::Mux::Ordered-&gt;assemble(
        MetaDB =&gt; {},
        Mirror =&gt; { mirror =&gt; "http://cpan.cpantesters.org" },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module multiplexes multiple CPAN::Common::Index objects, returning results in order.</p>
<p>For exact match queries, the first result is returned. For search queries, results from each index object are concatenated.</p> <h2>ATTRIBUTES</h2> <h3>resolvers</h3>
<pre>    An array reference of CPAN::Common::Index::* objects
</pre> <h2>METHODS</h2> <h3>assemble</h3>
<pre>    $index = CPAN::Common::Index::Mux::Ordered-&gt;assemble(
        MetaDB =&gt; {},
        Mirror =&gt; { mirror =&gt; &quot;http://www.cpan.org&quot; },
    );
</pre>
<p>This class method provides a shorthand for constructing a multiplexer. The arguments must be pairs of subclass suffixes and arguments. For example, &quot;MetaDB&quot; means to use &quot;CPAN::Common::Index::MetaDB&quot;. Empty arguments must be given as an empty hash reference.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
