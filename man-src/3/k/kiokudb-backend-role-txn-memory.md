---
title: "KiokuDB::Backend::Role::TXN::Memory(3)"
name: "kiokudb-backend-role-txn-memory"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-role-txn-memory/"
description: "KiokuDB::Backend::Role::TXN::Memory – In memory transactions."
---

<p>KiokuDB::Backend::Role::TXN::Memory – In memory transactions.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(KiokuDB::Backend::Role::TXN::Memory);
    sub commit_entries {
        my ( $self, @entries ) = @_;
        # atomically apply @entries
        # deleted entries have the deleted flag set
        # if an entry has no 'prev' entry it's an insert
        # otherwise it's an update
    }</code></pre><h2>DESCRIPTION</h2>
<p>This backend provides in memory transactions for backends which support atomic modification of data, but not full commit/rollback support.</p>
<p>This backend works by buffering all operations in memory. Entries are kept alive allowing read operations go to the live entry even for objects that are out of scope.</p>
<p>This implementation provides repeatable read level isolation. Durability, concurrency and atomicity are still the responsibility of the backend.</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>commit_entries</dt> 
<dd>Insert, update or delete entries as specified. <p>This operation should either fail or succeed atomically.</p> <p>Entries with &quot;deleted&quot; should be removed from the database, entries with a &quot;prev&quot; entry should be inserted, and all other entries should be updated.</p> <p>Multiple entries may be given for a single object, for instance an object that was first inserted and then modified will have an insert entry and an update entry.</p> </dd> 
<dt>get_from_storage</dt> 
<dd>Should be the same as &quot;get&quot; in KiokuDB::Backend. <p>When no memory buffered entries are available for the object one is fetched from the backend.</p> </dd> 
<dt>exists_in_storage</dt> 
<dd>Required as of KiokuDB version 0.37. <p>A fallback implementation is provided, but should not be used and will issue a deprecation warning.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
