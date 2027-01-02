---
title: "KiokuDB::TypeMap::Entry::Naive(3)"
name: "kiokudb-typemap-entry-naive"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry-naive/"
description: "KiokuDB::TypeMap::Entry::Naive – A typemap entry for \"simple\" objects"
---

<p>KiokuDB::TypeMap::Entry::Naive – A typemap entry for &quot;simple&quot; objects</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    KiokuDB::TypeMap-&gt;new(
        entires =&gt; {
            'My::Class' =&gt; KiokuDB::TypeMap::Entry::Naive-&gt;new,
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This typemap entry is suitable for plain objects that can be stored by simply walking them recursively.</p>
<p>Most objects fall into this category, but there are notable exceptions:</p>
<dl> 
<dt>XS based objects, using a pointer as a number</dt> 
<dd>When being deserialized the pointer value will no longer be valid, causing segfaults.</dd> 
<dt>Inside out objects</dt> 
<dd>Since the referent is really a flyweight object with no data, the object will be missing its attributes and a suitable typemap entry is required instead. <p>This applies to any object interacting with a global state of some sort.</p> </dd> 
<dt>Objects with magic</dt> 
<dd>Perl SV level magic is not retained, apart from tied values.</dd>
</dl> <h2>ATTRIBUTES</h2>
<dl> 
<dt>intrinsic</dt> 
<dd>If true the object will be collapsed without an ID as part of its parent.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
