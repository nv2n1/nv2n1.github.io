---
title: "KiokuDB::TypeMap::Entry::Std::Intrinsic(3)"
name: "kiokudb-typemap-entry-std-intrinsic"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry-std-intrinsic/"
description: "KiokuDB::TypeMap::Entry::Std::Intrinsic – Provides a compile_collapse implementation."
---

<p>KiokuDB::TypeMap::Entry::Std::Intrinsic – Provides a compile_collapse implementation.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>TODO</code></pre><h2>DESCRIPTION</h2>
<p>This role provides a compile_collapse implementation by breaking it down and requiring the implementation of a 'compile_collapse_body' method.</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>compile_collapse_body</dt> 
<dd>Must return a code reference or a method name. The method is called on the KiokuDB::Collapser, with a hash of parameters. The parameters can include (but are not limited to) the following:</dd>
</dl> <dl> 
<dt>object</dt> 
<dd>The object to collapse.</dd> 
<dt>id</dt> 
<dd>The id under which the object is to be stored.</dd> 
<dt>class</dt> 
<dd>The type of &quot;object&quot;.</dd>
</dl> <p>The method should return a KiokuDB::Reference object.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
