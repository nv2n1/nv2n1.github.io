---
title: "DBIx::Class::Storage::DBI::Replicated::Balancer::First(3)"
name: "dbix-class-storage-dbi-replicated-balancer-first"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-replicated-balancer-first/"
description: "DBIx::Class::Storage::DBI::Replicated::Balancer::First – Just get the First Balancer"
---

<p>DBIx::Class::Storage::DBI::Replicated::Balancer::First – Just get the First Balancer</p> <h2>SYNOPSIS</h2>
<p>This class is used internally by DBIx::Class::Storage::DBI::Replicated. You shouldn't need to create instances of this class.</p><h2>DESCRIPTION</h2>
<p>Given a pool (DBIx::Class::Storage::DBI::Replicated::Pool) of replicated database's (DBIx::Class::Storage::DBI::Replicated::Replicant), defines a method by which query load can be spread out across each replicant in the pool.</p>
<p>This Balancer just gets whichever is the first replicant in the pool.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h2>METHODS</h2>
<p>This class defines the following methods.</p> <h3>next_storage</h3>
<p>Just get the first storage. Probably only good when you have one replicant.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
