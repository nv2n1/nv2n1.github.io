---
title: "KiokuDB::Reference(3)"
name: "kiokudb-reference"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-reference/"
description: "KiokuDB::Reference – A symbolic reference to another KiokuDB::Entry."
---

<p>KiokuDB::Reference – A symbolic reference to another KiokuDB::Entry.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    my $ref = KiokuDB::Reference-&gt;new(
        id =&gt; $some_id,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This object serves as an internal marker to point to entries by UID.</p>
<p>The linker resolves these references by searching the live object set and loading entries from the backend as necessary.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>The ID this entry refers to</dd> 
<dt>is_weak</dt> 
<dd>This reference is weak.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
