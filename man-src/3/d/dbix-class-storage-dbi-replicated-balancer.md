---
title: "DBIx::Class::Storage::DBI::Replicated::Balancer(3)"
name: "dbix-class-storage-dbi-replicated-balancer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-replicated-balancer/"
description: "DBIx::Class::Storage::DBI::Replicated::Balancer – A Software Load Balancer"
---

<p>DBIx::Class::Storage::DBI::Replicated::Balancer – A Software Load Balancer</p> <h2>SYNOPSIS</h2>
<pre><code>This role is used internally by DBIx::Class::Storage::DBI::Replicated.</code></pre><h2>DESCRIPTION</h2>
<p>Given a pool (DBIx::Class::Storage::DBI::Replicated::Pool) of replicated database's (DBIx::Class::Storage::DBI::Replicated::Replicant), defines a method by which query load can be spread out across each replicant in the pool.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h3>auto_validate_every ($seconds)</h3>
<p>If auto_validate has some sort of value, run &quot;validate_replicants&quot; in DBIx::Class::Storage::DBI::Replicated::Pool every $seconds. Be careful with this, because if you set it to 0 you will end up validating every query.</p> <h3>master</h3>
<p>The DBIx::Class::Storage::DBI object that is the master database all the replicants are trying to follow. The balancer needs to know it since it's the ultimate fallback.</p> <h3>pool</h3>
<p>The DBIx::Class::Storage::DBI::Replicated::Pool object that we are trying to balance.</p> <h3>current_replicant</h3>
<p>Replicant storages (slaves) handle all read only traffic. The assumption is that your database will become readbound well before it becomes write bound and that being able to spread your read only traffic around to multiple databases is going to help you to scale traffic.</p>
<p>This attribute returns the next slave to handle a read request. Your &quot;pool&quot; attribute has methods to help you shuffle through all the available replicants via its balancer object.</p> <h2>METHODS</h2>
<p>This class defines the following methods.</p> <h3>_build_current_replicant</h3>
<p>Lazy builder for the &quot;current_replicant&quot; attribute.</p> <h3>next_storage</h3>
<p>This method should be defined in the class which consumes this role.</p>
<p>Given a pool object, return the next replicant that will serve queries. The default behavior is to grab the first replicant it finds but you can write your own subclasses of DBIx::Class::Storage::DBI::Replicated::Balancer to support other balance systems.</p>
<p>This returns from the pool of active replicants. If there are no active replicants, then you should have it return the master as an ultimate fallback.</p> <h3>around: next_storage</h3>
<p>Advice on next storage to add the autovalidation. We have this broken out so that it's easier to break out the auto validation into a role.</p>
<p>This also returns the master in the case that none of the replicants are active or just forgot to create them :)</p> <h3>increment_storage</h3>
<p>Rolls the Storage to whatever is next in the queue, as defined by the Balancer.</p> <h3>around: select</h3>
<p>Advice on the select attribute. Each time we use a replicant we need to change it via the storage pool algorithm. That way we are spreading the load evenly (hopefully) across existing capacity.</p> <h3>around: select_single</h3>
<p>Advice on the select_single attribute. Each time we use a replicant we need to change it via the storage pool algorithm. That way we are spreading the load evenly (hopefully) across existing capacity.</p> <h3>before: columns_info_for</h3>
<p>Advice on the current_replicant_storage attribute. Each time we use a replicant we need to change it via the storage pool algorithm. That way we are spreading the load evenly (hopefully) across existing capacity.</p> <h3>_get_forced_pool ($name)</h3>
<p>Given an identifier, find the most correct storage object to handle the query.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
