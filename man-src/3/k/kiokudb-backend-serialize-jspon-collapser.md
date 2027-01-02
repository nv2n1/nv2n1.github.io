---
title: "KiokuDB::Backend::Serialize::JSPON::Collapser(3)"
name: "kiokudb-backend-serialize-jspon-collapser"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-serialize-jspon-collapser/"
description: "KiokuDB::Backend::Serialize::JSPON::Collapser – Collapse entry data to JSPON compliant structures"
---

<p>KiokuDB::Backend::Serialize::JSPON::Collapser – Collapse entry data to JSPON compliant structures</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = KiokuDB::Backend::Serialize::JSPON::Collapser-&gt;new(
        id_field =&gt; "_id",
    );
    my $hashref = $c-&gt;collapse_jspon($entry);</code></pre><h2>DESCRIPTION</h2>
<p>This object is used by KiokuDB::Backend::Serialize::JSPON to convert KiokuDB::Entry objects to JSPON compliant structures.</p> <h2>ATTRIBUTES</h2>
<p>See KiokuDB::Backend::Serialize::JSPON::Converter for attributes shared by KiokuDB::Backend::Serialize::JSPON::Collapser and KiokuDB::Backend::Serialize::JSPON::Expander.</p> <h2>METHODS</h2>
<dl> 
<dt>collapse_jspon $entry</dt> 
<dd>Collapses the entry recursively, returning a JSPON compliant data structure suitable for serialization as a JSON string.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
