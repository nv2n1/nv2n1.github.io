---
title: "KiokuDB::TypeMap::Entry::Alias(3)"
name: "kiokudb-typemap-entry-alias"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry-alias/"
description: "KiokuDB::TypeMap::Entry::Alias – An alias in the typemap to another entry"
---

<p>KiokuDB::TypeMap::Entry::Alias – An alias in the typemap to another entry</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    my $typemap = KiokuDB::TypeMap-&gt;new(
        entries =&gt; {
            'Some::Class' =&gt; KiokuDB::TypeMap::Entry::Alias-&gt;new(
                to =&gt; "Some::Other::Class",
            ),
            'Some::Other::Class' =&gt; ...,
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This pseudo-entry directs the typemap resolution to re-resolve with the key in the &quot;to&quot; field.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
