---
title: "KiokuDB::Linker(3)"
name: "kiokudb-linker"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-linker/"
description: "KiokuDB::Linker – Relinks live objects from storage entries"
---

<p>KiokuDB::Linker – Relinks live objects from storage entries</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    # mostly internal</code></pre><h2>DESCRIPTION</h2>
<p>The linker reconnects entry data, recreating the connected object graph in memory.</p>
<p>The linkage process starts with an ID (or several IDs) to be loaded passed to the &quot;get_or_load_objects&quot; method.</p>
<p>This ID will first be searched for in the live object set (KiokuDB::LiveObjects). If the object is already live, then it will be returned as is.</p>
<p>If the object is not live, then the corresponding entry is fetched from the backend, and expanded into an actual instance.</p>
<p>Expansion consults the KiokuDB::TypeMap using KiokuDB::TypeMap::Resolver, to find the correct typemap entry (see &quot;COLLAPSING STRATEGIES&quot; in KiokuDB::Collapser and KiokuDB::TypeMap), and that is used for the actual expansion.</p>
<p>Most of the grunt work is delegated by the entries back to the linker using the &quot;inflate_data&quot; method, which handles circular structures, retrying of tied structures, etc.</p>
<p>Inflated objects are registered with KiokuDB::LiveObjects, and get inserted into the current live object scope (KiokuDB::LiveObjects::Scope). The scope's job is to maintain a reference count of at least 1 for any loaded object, until it is destroyed itself. This ensures that weak references are not destroyed prematurely, but allows their use in order to avoid memory leaks.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
