---
title: "KiokuDB::TypeMap::Entry::Passthrough(3)"
name: "kiokudb-typemap-entry-passthrough"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry-passthrough/"
description: "KiokuDB::TypeMap::Entry::Passthrough – A typemap entry of objects that will be serialized by the backend."
---

<p>KiokuDB::TypeMap::Entry::Passthrough – A typemap entry of objects that will be serialized by the backend.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    KiokuDB::TypeMap-&gt;new(
        entires =&gt; {
            'Value::Object' =&gt; KiokuDB::TypeMap::Entry::Naive-&gt;new,
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This typemap entry delegates the handling of certain objects to the backend.</p>
<p>A prime example is DateTime being handled by KiokuDB::Backend::Serialize::Storable. DateTime has efficient Storable hooks, and does not refer to any domain objects, so it is safe to assume that it can just be passed through for serialization.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>intrinsic</dt> 
<dd>If true the object will be just left in place. <p>If false, the object will get its own ID and entry, and the object will be in the &quot;data&quot; field of that entry.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
