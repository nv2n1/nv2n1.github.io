---
title: "DBIx::Class::Storage::DBI::Replicated::Balancer::Random(3)"
name: "dbix-class-storage-dbi-replicated-balancer-random"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-replicated-balancer-random/"
description: "DBIx::Class::Storage::DBI::Replicated::Balancer::Random – A 'random' Balancer"
---

<p>DBIx::Class::Storage::DBI::Replicated::Balancer::Random – A 'random' Balancer</p> <h2>SYNOPSIS</h2>
<p>This class is used internally by DBIx::Class::Storage::DBI::Replicated. You shouldn't need to create instances of this class.</p><h2>DESCRIPTION</h2>
<p>Given a pool (DBIx::Class::Storage::DBI::Replicated::Pool) of replicated database's (DBIx::Class::Storage::DBI::Replicated::Replicant), defines a method by which query load can be spread out across each replicant in the pool.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h3>master_read_weight</h3>
<p>A number greater than 0 that specifies what weight to give the master when choosing which backend to execute a read query on. A value of 0, which is the default, does no reads from master, while a value of 1 gives it the same priority as any single replicant.</p>
<p>For example: if you have 2 replicants, and a &quot;master_read_weight&quot; of 0.5, the chance of reading from master will be &quot;20%&quot;.</p>
<p>You can set it to a value higher than 1, making master have higher weight than any single replicant, if for example you have a very powerful master.</p> <h2>METHODS</h2>
<p>This class defines the following methods.</p> <h3>next_storage</h3>
<p>Returns an active replicant at random. Please note that due to the nature of the word 'random' this means it's possible for a particular active replicant to be requested several times in a row.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
