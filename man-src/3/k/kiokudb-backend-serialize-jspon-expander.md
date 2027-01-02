---
title: "KiokuDB::Backend::Serialize::JSPON::Expander(3)"
name: "kiokudb-backend-serialize-jspon-expander"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-serialize-jspon-expander/"
description: "KiokuDB::Backend::Serialize::JSPON::Expander – Inflate JSPON to entry data."
---

<p>KiokuDB::Backend::Serialize::JSPON::Expander – Inflate JSPON to entry data.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = KiokuDB::Backend::Serialize::JSPON::Expander-&gt;new(
        id_field =&gt; "_id",
    );
    my $entry = $c-&gt;collapse_jspon($hashref);</code></pre><h2>DESCRIPTION</h2>
<p>This object is used by KiokuDB::Backend::Serialize::JSPON to expand JSPON compliant hash references to KiokuDB::Entry objects.</p> <h2>ATTRIBUTES</h2>
<p>See KiokuDB::Backend::Serialize::JSPON::Converter for attributes shared by KiokuDB::Backend::Serialize::JSPON::Collapser and KiokuDB::Backend::Serialize::JSPON::Expander.</p> <h2>METHODS</h2>
<dl> 
<dt>expand_jspon $hashref</dt> 
<dd>Recursively inflates the hash reference, returning a KiokuDB::Entry object.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
