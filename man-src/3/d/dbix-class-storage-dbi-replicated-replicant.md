---
title: "DBIx::Class::Storage::DBI::Replicated::Replicant(3)"
name: "dbix-class-storage-dbi-replicated-replicant"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-replicated-replicant/"
description: "DBIx::Class::Storage::DBI::Replicated::Replicant – A replicated DBI Storage Role"
---

<p>DBIx::Class::Storage::DBI::Replicated::Replicant – A replicated DBI Storage Role</p> <h2>SYNOPSIS</h2>
<pre><code>This class is used internally by DBIx::Class::Storage::DBI::Replicated.</code></pre><h2>DESCRIPTION</h2>
<p>Replicants are DBI Storages that follow a master DBI Storage. Typically this is accomplished via an external replication system. Please see the documents for DBIx::Class::Storage::DBI::Replicated for more details.</p>
<p>This class exists to define methods of a DBI Storage that only make sense when it's a classic 'slave' in a pool of slave databases which replicate from a given master database.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h3>active</h3>
<p>This is a boolean which allows you to programmatically activate or deactivate a replicant from the pool. This way you can do stuff like disallow a replicant when it gets too far behind the master, if it stops replicating, etc.</p>
<p>This attribute DOES NOT reflect a replicant's internal status, i.e. if it is properly replicating from a master and has not fallen too many seconds behind a reliability threshold. For that, use &quot;is_replicating&quot; in DBIx::Class::Storage::DBI::Replicated and &quot;lag_behind_master&quot; in DBIx::Class::Storage::DBI::Replicated. Since the implementation of those functions database specific (and not all DBIC supported DBs support replication) you should refer your database-specific storage driver for more information.</p> <h3>master</h3>
<p>Reference to the master Storage.</p> <h2>METHODS</h2>
<p>This class defines the following methods.</p> <h3>debugobj</h3>
<p>Override the debugobj method to redirect this method call back to the master.</p> <h2>ALSO SEE</h2>
<p>&lt;http://en.wikipedia.org/wiki/Replicant&gt;, DBIx::Class::Storage::DBI::Replicated</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
