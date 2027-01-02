---
title: "KiokuDB::Backend::Serialize::Storable(3)"
name: "kiokudb-backend-serialize-storable"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-serialize-storable/"
description: "KiokuDB::Backend::Serialize::Storable – Storable based serialization of KiokuDB::Entry objects."
---

<p>KiokuDB::Backend::Serialize::Storable – Storable based serialization of KiokuDB::Entry objects.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyBackend;
    with qw(KiokuDB::Backend::Serialize::Storable;</code></pre><h2>DESCRIPTION</h2>
<p>This role provides Storable based serialization of KiokuDB::Entry objects for a backend, with streaming capabilities.</p>
<p>KiokuDB::Backend::Serialize::Delegate is preferred to using this directly.</p> <h2>METHODS</h2>
<dl> 
<dt>serialize $entry</dt> 
<dd>Uses &quot;nstore&quot; in Storable</dd> 
<dt>deserialize $blob</dt> 
<dd>Uses &quot;thaw&quot; in Storable</dd> 
<dt>serialize_to_stream $fh, $entry</dt> 
<dd>Uses &quot;nstore_fd&quot; in Storable.</dd> 
<dt>deserialize_from_stream $fh</dt> 
<dd>Uses &quot;fd_retrieve&quot; in Storable.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
