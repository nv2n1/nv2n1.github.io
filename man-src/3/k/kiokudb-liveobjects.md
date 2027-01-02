---
title: "KiokuDB::LiveObjects(3)"
name: "kiokudb-liveobjects"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-liveobjects/"
description: "KiokuDB::LiveObjects – Live object set tracking"
---

<p>KiokuDB::LiveObjects – Live object set tracking</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    $live_objects-&gt;insert( $entry =&gt; $object );
    $live_objects-&gt;insert( $id =&gt; $object );
    my $id = $live_objects-&gt;object_to_id( $object );
    my $obj = $live_objects-&gt;id_to_object( $id );
    my $scope = $live_objects-&gt;new_scope;</code></pre><h2>DESCRIPTION</h2>
<p>This object keeps track of the set of live objects, their associated IDs, and the storage entries.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>clear_leaks</dt> 
<dd>Boolean. Defaults to false. <p>If true, when the last known scope is removed but some objects are still live they will be removed from the live object set.</p> <p>Note that this does <b>NOT</b> prevent leaks (memory cannot be reclaimed), it merely prevents stale objects from staying loaded.</p> </dd> 
<dt>leak_tracker</dt> 
<dd>This is a coderef or object. <p>If any objects are leaked (see &quot;clear_leaks&quot;) then the this can be used to report them, or to break the circular structure.</p> <p>When an object is provided the &quot;leaked_objects&quot; method is called. The coderef is simply invoked with the objects as arguments.</p> <p>Triggered after &quot;clear_leaks&quot; causes &quot;clear&quot; to be called.</p> <p>For example, to break cycles you can use Data::Structure::Util's &quot;circular_off&quot; function:</p>  <pre>    use Data::Structure::Util qw(circular_off);
    $dir-&gt;live_objects-&gt;leak_tracker(sub {
        my @leaked_objects = @_;
        circular_off($_) for @leaked_objects;
    });
    </pre> </dd> 
<dt>keep_entries</dt> 
<dd><b>EXPERIMENTAL</b> <p>When true (the default), KiokuDB::Entries loaded from the backend or created by the collapser are kept around.</p> <p>This results in a considerable memory overhead, so it's no longer required.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>insert</dt> 
<dd>Takes pairs, id or entry as the key, and object as the value, registering the objects.</dd> 
<dt>objects_to_ids</dt> 
 
<dt>object_to_id</dt> 
<dd>Given objects, returns their IDs, or undef for objects which not registered.</dd> 
<dt>objects_to_entries</dt> 
 
<dt>object_to_entry</dt> 
<dd>Given objects, find the corresponding entries.</dd> 
<dt>ids_to_objects</dt> 
 
<dt>id_to_object</dt> 
<dd>Given IDs, find the corresponding objects.</dd> 
<dt>ids_to_entries</dt> 
<dd>Given IDs, find the corresponding entries.</dd> 
<dt>update_entries</dt> 
<dd>Given entries, replaces the live entries of the corresponding objects with the newly updated ones. <p>The objects must already be in the live object set.</p> <p>This method is called on a successful transaction commit.</p> </dd> 
<dt>new_scope</dt> 
<dd>Creates a new KiokuDB::LiveObjects::Scope, with the current scope as its parent.</dd> 
<dt>current_scope</dt> 
<dd>The current KiokuDB::LiveObjects::Scope instance. <p>This is the scope into which newly registered objects are pushed.</p> </dd> 
<dt>new_txn</dt> 
<dd>Creates a new KiokuDB::LiveObjects::TXNScope, with the current txn scope as its parent.</dd> 
<dt>txn_scope</dt> 
<dd>The current KiokuDB::LiveObjects::TXNScope.</dd> 
<dt>clear</dt> 
<dd>Forces a clear of the live object set. <p>This removes all objects and entries, and can be useful in the case of leaks (to prevent false positives on lookups).</p> <p>Note that this does not actually break the circular structures, so the leak is unresolved, but the objects are no longer considered live by the KiokuDB instance.</p> </dd> 
<dt>live_entries</dt> 
 
<dt>live_objects</dt> 
 
<dt>live_ids</dt> 
<dd>Enumerates the live entries, objects or ids.</dd> 
<dt>rollback_entries</dt> 
<dd>Called by &quot;rollback&quot; in KiokuDB::LiveObjects::TXNScope.</dd> 
<dt>remove</dt> 
<dd>Removes entries from the live object set.</dd> 
<dt>remove_scope $scope</dt> 
<dd>Removes a scope from the set of known scopes. <p>Also calls &quot;detach_scope&quot;, and calls &quot;KiokuDB::LiveObjects::Scope/clear&quot; on the scope itself.</p> </dd> 
<dt>detach_scope $scope</dt> 
<dd>Detaches $scope if it's the current scope. <p>This prevents &quot;push&quot; from being called on this scope object implicitly anymore.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
