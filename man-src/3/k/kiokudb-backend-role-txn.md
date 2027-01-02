---
title: "KiokuDB::Backend::Role::TXN(3)"
name: "kiokudb-backend-role-txn"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-role-txn/"
description: "KiokuDB::Backend::Role::TXN – Backend level transaction support."
---

<p>KiokuDB::Backend::Role::TXN – Backend level transaction support.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyBackend;
    use Moose;
    with qw(
        KiokuDB::Backend
        KiokuDB::Backend::Role::TXN
    );
    sub txn_begin { ... }
    sub txn_commit { ... }
    sub txn_rollback { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This API is inspired by standard database transactions much like you get with DBI.</p>
<p>This is the low level interface required by &quot;txn_do&quot; in KiokuDB.</p> <h2>OPTIONAL METHODS</h2>
<dl> 
<dt>txn_do $code, %callbacks</dt> 
<dd>This method should evaluate the code reference in the context of a transaction, inside an &quot;eval&quot;. If any errors are caught the transaction should be aborted, otherwise it should be committed. This is much like &quot;txn_do&quot; in DBIx::Class::Schema. <p>The &quot;rollback&quot; callback should be fired when the transaction will be aborted.</p> </dd>
</dl> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>txn_begin [ $parent_txn ]</dt> 
<dd>Begin a new transaction. <p>This method can return a transaction handle that will later be passed to &quot;txn_commit&quot; or &quot;txn_rollback&quot; as necessary.</p> <p>The current handle will be passed to nested calls to &quot;txn_begin&quot;.</p> </dd> 
<dt>txn_commit $txn</dt> 
<dd>Commit the transaction.</dd> 
<dt>txn_rollback $txn</dt> 
<dd>Rollback the transaction.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
