---
title: "KiokuDB::Role::API(3)"
name: "kiokudb-role-api"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-role-api/"
description: "KiokuDB::Role::API – Role for KiokuDB api (used to setup delegations)."
---

<p>KiokuDB::Role::API – Role for KiokuDB api (used to setup delegations).</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    has directory =&gt; (
        isa =&gt; "KiokuDB",
        handles =&gt; "KiokuDB::Role::API",
    );</code></pre><h2>DESCRIPTION</h2>
<p>This role provides &quot;requires&quot; declarations for the runtime methods of KiokuDB. This is useful for setting up delegations.</p>
<p>This is used in e.g. KiokuX::User.</p> <h2>METHODS</h2>
<dl> 
<dt>new_scope</dt> 
 
<dt>txn_do</dt> 
 
<dt>lookup</dt> 
 
<dt>exists</dt> 
 
<dt>store</dt> 
 
<dt>insert</dt> 
 
<dt>update</dt> 
 
<dt>deep_update</dt> 
 
<dt>delete</dt> 
 
<dt>is_root</dt> 
 
<dt>set_root</dt> 
 
<dt>unset_root</dt> 
 
<dt>search</dt> 
 
<dt>all_objects</dt> 
 
<dt>root_set</dt> 
 
<dt>grep</dt> 
 
<dt>scan</dt> 
 
<dt>clear_live_objects</dt> 
 
<dt>new_scope</dt> 
 
<dt>object_to_id</dt> 
 
<dt>objects_to_ids</dt> 
 
<dt>id_to_object</dt> 
 
<dt>ids_to_objects</dt> 
 
<dt>live_objects</dt> 
 
<dt>directory</dt> 
<dd>The &quot;directory&quot; method should be used to fetch the actual KiokuDB delegate. This will work no matter how deeply it is nested.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
