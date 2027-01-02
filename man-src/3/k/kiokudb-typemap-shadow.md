---
title: "KiokuDB::TypeMap::Shadow(3)"
name: "kiokudb-typemap-shadow"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-shadow/"
description: "KiokuDB::TypeMap::Shadow – Try a list of KiokuDB::TypeMaps in order"
---

<p>KiokuDB::TypeMap::Shadow – Try a list of KiokuDB::TypeMaps in order</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    KiokuDB-&gt;new(
        backend =&gt; ...,
        typemap =&gt; KiokuDB::TypeMap::Shadow-&gt;new(
            typemaps =&gt; [
                $first,
                $second,
            ],
        ),
    );</code></pre><h2>DESCRIPTION</h2>
<p>This class is useful for performing mixin inheritance like merging of typemaps, by shadowing an ordered list.</p>
<p>This is used internally to overlay the user typemap on top of the KiokuDB::TypeMap::Default instance provided by the backend.</p>
<p>This differs from using &quot;includes&quot; in KiokuDB::TypeMap because that inclusion is computed symmetrically, like roles.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
