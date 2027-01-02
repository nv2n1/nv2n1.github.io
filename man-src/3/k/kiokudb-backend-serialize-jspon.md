---
title: "KiokuDB::Backend::Serialize::JSPON(3)"
name: "kiokudb-backend-serialize-jspon"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-serialize-jspon/"
description: "KiokuDB::Backend::Serialize::JSPON – JSPON serialization helper"
---

<p>KiokuDB::Backend::Serialize::JSPON – JSPON serialization helper</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(KiokuDB::Backend::Serialize::JSPON);</code></pre><h2>DESCRIPTION</h2>
<p>This serialization role provides JSPON semantics for KiokuDB::Entry and KiokuDB::Reference objects.</p>
<p>For serialization to JSON strings see KiokuDB::Backend::Serialize::JSON.</p> <h2>METHODS</h2>
<dl> 
<dt>expand_jspon</dt> 
<dd>See &quot;expand_jspon&quot; in KiokuDB::Backend::Serialize::JSPON::Expander</dd> 
<dt>collapse_jspon</dt> 
<dd>See &quot;collapse_jspon&quot; in KiokuDB::Backend::Serialize::JSPON::Collapser</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
