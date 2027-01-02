---
title: "DBIx::Class::Storage::TxnScopeGuard(3)"
name: "dbix-class-storage-txnscopeguard"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-txnscopeguard/"
description: "DBIx::Class::Storage::TxnScopeGuard – Scope-based transaction handling"
---

<p>DBIx::Class::Storage::TxnScopeGuard – Scope-based transaction handling</p> <h2>SYNOPSIS</h2>
<pre><code> sub foo {
   my ($self, $schema) = @_;
   my $guard = $schema-&gt;txn_scope_guard;
   # Multiple database operations here
   $guard-&gt;commit;
 }</code></pre><h2>DESCRIPTION</h2>
<p>An object that behaves much like Scope::Guard, but hardcoded to do the right thing with transactions in DBIx::Class.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creating an instance of this class will start a new transaction (by implicitly calling &quot;txn_begin&quot; in DBIx::Class::Storage. Expects a DBIx::Class::Storage object as its only argument.</p> <h3>commit</h3>
<p>Commit the transaction, and stop guarding the scope. If this method is not called and this object goes out of scope (e.g. an exception is thrown) then the transaction is rolled back, via &quot;txn_rollback&quot; in DBIx::Class::Storage</p> <h2>SEE ALSO</h2>
<p>&quot;txn_scope_guard&quot; in DBIx::Class::Schema.</p>
<p>Scope::Guard by chocolateboy (inspiration for this module)</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
