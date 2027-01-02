---
title: "DBIx::Class::Storage::DBI::Replicated(3)"
name: "dbix-class-storage-dbi-replicated"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-replicated/"
description: "DBIx::Class::Storage::DBI::Replicated – BETA Replicated database support"
---

<p>DBIx::Class::Storage::DBI::Replicated – BETA Replicated database support</p> <h2>SYNOPSIS</h2>
<p>The Following example shows how to change an existing $schema to a replicated storage type, add some replicated (read-only) databases, and perform reporting tasks.</p><p>You should set the 'storage_type attribute to a replicated type. You should also define your arguments, such as which balancer you want and any arguments that the Pool object should get.</p><pre><code>  my $schema = Schema::Class-&gt;clone;
  $schema-&gt;storage_type(['::DBI::Replicated', { balancer_type =&gt; '::Random' }]);
  $schema-&gt;connection(...);</code></pre><p>Next, you need to add in the Replicants. Basically this is an array of arrayrefs, where each arrayref is database connect information. Think of these arguments as what you'd pass to the 'normal' $schema-&gt;connect method.</p><pre><code>  $schema-&gt;storage-&gt;connect_replicants(
    [$dsn1, $user, $pass, \%opts],
    [$dsn2, $user, $pass, \%opts],
    [$dsn3, $user, $pass, \%opts],
  );</code></pre><p>Now, just use the $schema as you normally would. Automatically all reads will be delegated to the replicants, while writes to the master.</p><pre><code>  $schema-&gt;resultset('Source')-&gt;search({name=&gt;'etc'});</code></pre><p>You can force a given query to use a particular storage using the search attribute 'force_pool'. For example:</p><pre><code>  my $rs = $schema-&gt;resultset('Source')-&gt;search(undef, {force_pool=&gt;'master'});</code></pre><p>Now $rs will force everything (both reads and writes) to use whatever was setup as the master storage. 'master' is hardcoded to always point to the Master, but you can also use any Replicant name. Please see: DBIx::Class::Storage::DBI::Replicated::Pool and the replicants attribute for more.</p><p>Also see transactions and "execute_reliably" for alternative ways to force read traffic to the master. In general, you should wrap your statements in a transaction when you are reading and writing to the same tables at the same time, since your replicants will often lag a bit behind the master.</p><p>If you have a multi-statement read only transaction you can force it to select a random server in the pool by:</p><pre><code>  my $rs = $schema-&gt;resultset('Source')-&gt;search( undef,
    { force_pool =&gt; $db-&gt;storage-&gt;read_handler-&gt;next_storage }
  );</code></pre><h2>DESCRIPTION</h2>
<p>Warning: This class is marked BETA. This has been running a production website using MySQL native replication as its backend and we have some decent test coverage but the code hasn't yet been stressed by a variety of databases. Individual DBs may have quirks we are not aware of. Please use this in first development and pass along your experiences/bug fixes.</p>
<p>This class implements replicated data store for DBI. Currently you can define one master and numerous slave database connections. All write-type queries (INSERT, UPDATE, DELETE and even LAST_INSERT_ID) are routed to master database, all read-type queries (SELECTs) go to the slave database.</p>
<p>Basically, any method request that DBIx::Class::Storage::DBI would normally handle gets delegated to one of the two attributes: &quot;read_handler&quot; or to &quot;write_handler&quot;. Additionally, some methods need to be distributed to all existing storages. This way our storage class is a drop in replacement for DBIx::Class::Storage::DBI.</p>
<p>Read traffic is spread across the replicants (slaves) occurring to a user selected algorithm. The default algorithm is random weighted.</p> <h2>NOTES</h2>
<p>The consistency between master and replicants is database specific. The Pool gives you a method to validate its replicants, removing and replacing them when they fail/pass predefined criteria. Please make careful use of the ways to force a query to run against Master when needed.</p> <h2>REQUIREMENTS</h2>
<p>Replicated Storage has additional requirements not currently part of DBIx::Class. See DBIx::Class::Optional::Dependencies for more details.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h3>schema</h3>
<p>The underlying DBIx::Class::Schema object this storage is attaching</p> <h3>pool_type</h3>
<p>Contains the classname which will instantiate the &quot;pool&quot; object. Defaults to: DBIx::Class::Storage::DBI::Replicated::Pool.</p> <h3>pool_args</h3>
<p>Contains a hashref of initialized information to pass to the Balancer object. See DBIx::Class::Storage::DBI::Replicated::Pool for available arguments.</p> <h3>balancer_type</h3>
<p>The replication pool requires a balance class to provider the methods for choose how to spread the query load across each replicant in the pool.</p> <h3>balancer_args</h3>
<p>Contains a hashref of initialized information to pass to the Balancer object. See DBIx::Class::Storage::DBI::Replicated::Balancer for available arguments.</p> <h3>pool</h3>
<p>Is a DBIx::Class::Storage::DBI::Replicated::Pool or derived class. This is a container class for one or more replicated databases.</p> <h3>balancer</h3>
<p>Is a DBIx::Class::Storage::DBI::Replicated::Balancer or derived class. This is a class that takes a pool (DBIx::Class::Storage::DBI::Replicated::Pool)</p> <h3>master</h3>
<p>The master defines the canonical state for a pool of connected databases. All the replicants are expected to match this databases state. Thus, in a classic Master / Slaves distributed system, all the slaves are expected to replicate the Master's state as quick as possible. This is the only database in the pool of databases that is allowed to handle write traffic.</p> <h2>ATTRIBUTES IMPLEMENTING THE DBIx::Storage::DBI INTERFACE</h2>
<p>The following methods are delegated all the methods required for the DBIx::Class::Storage::DBI interface.</p> <h3>read_handler</h3>
<p>Defines an object that implements the read side of DBIx::Class::Storage::DBI.</p> <h3>write_handler</h3>
<p>Defines an object that implements the write side of DBIx::Class::Storage::DBI, as well as methods that don't write or read that can be called on only one storage, methods that return a $dbh, and any methods that don't make sense to run on a replicant.</p> <h3>around: connect_info</h3>
<p>Preserves master's &quot;connect_info&quot; options (for merging with replicants.) Also sets any Replicated-related options from connect_info, such as &quot;pool_type&quot;, &quot;pool_args&quot;, &quot;balancer_type&quot; and &quot;balancer_args&quot;.</p> <h2>METHODS</h2>
<p>This class defines the following methods.</p> <h3>BUILDARGS</h3>
<p>DBIx::Class::Schema when instantiating its storage passed itself as the first argument. So we need to massage the arguments a bit so that all the bits get put into the correct places.</p> <h3>_build_master</h3>
<p>Lazy builder for the &quot;master&quot; attribute.</p> <h3>_build_pool</h3>
<p>Lazy builder for the &quot;pool&quot; attribute.</p> <h3>_build_balancer</h3>
<p>Lazy builder for the &quot;balancer&quot; attribute. This takes a Pool object so that the balancer knows which pool it's balancing.</p> <h3>_build_write_handler</h3>
<p>Lazy builder for the &quot;write_handler&quot; attribute. The default is to set this to the &quot;master&quot;.</p> <h3>_build_read_handler</h3>
<p>Lazy builder for the &quot;read_handler&quot; attribute. The default is to set this to the &quot;balancer&quot;.</p> <h3>around: connect_replicants</h3>
<p>All calls to connect_replicants needs to have an existing $schema tacked onto top of the args, since DBIx::Class::Storage::DBI needs it, and any connect_info options merged with the master, with replicant opts having higher priority.</p> <h3>all_storages</h3>
<p>Returns an array of all the connected storage backends. The first element in the returned array is the master, and the rest are each of the replicants.</p> <h3>execute_reliably ($coderef, ?@args)</h3>
<p>Given a coderef, saves the current state of the &quot;read_handler&quot;, forces it to use reliable storage (e.g. sets it to the master), executes a coderef and then restores the original state.</p>
<p>Example:</p>

<pre>  my $reliably = sub {
    my $name = shift @_;
    $schema-&gt;resultset('User')-&gt;create({name=&gt;$name});
    my $user_rs = $schema-&gt;resultset('User')-&gt;find({name=&gt;$name});
    return $user_rs;
  };
  my $user_rs = $schema-&gt;storage-&gt;execute_reliably($reliably, 'John');
</pre>
<p>Use this when you must be certain of your database state, such as when you just inserted something and need to get a resultset including it, etc.</p> <h3>set_reliable_storage</h3>
<p>Sets the current $schema to be 'reliable', that is all queries, both read and write are sent to the master</p> <h3>set_balanced_storage</h3>
<p>Sets the current $schema to be use the &lt;/balancer&gt; for all reads, while all writes are sent to the master only</p> <h3>connected</h3>
<p>Check that the master and at least one of the replicants is connected.</p> <h3>ensure_connected</h3>
<p>Make sure all the storages are connected.</p> <h3>limit_dialect</h3>
<p>Set the limit_dialect for all existing storages</p> <h3>quote_char</h3>
<p>Set the quote_char for all existing storages</p> <h3>name_sep</h3>
<p>Set the name_sep for all existing storages</p> <h3>set_schema</h3>
<p>Set the schema object for all existing storages</p> <h3>debug</h3>
<p>set a debug flag across all storages</p> <h3>debugobj</h3>
<p>set a debug object</p> <h3>debugfh</h3>
<p>set a debugfh object</p> <h3>debugcb</h3>
<p>set a debug callback</p> <h3>disconnect</h3>
<p>disconnect everything</p> <h3>cursor_class</h3>
<p>set cursor class on all storages, or return master's</p> <h3>cursor</h3>
<p>set cursor class on all storages, or return master's, alias for &quot;cursor_class&quot; above.</p> <h3>unsafe</h3>
<p>sets the &quot;unsafe&quot; in DBIx::Class::Storage::DBI option on all storages or returns master's current setting</p> <h3>disable_sth_caching</h3>
<p>sets the &quot;disable_sth_caching&quot; in DBIx::Class::Storage::DBI option on all storages or returns master's current setting</p> <h3>lag_behind_master</h3>
<p>returns the highest Replicant &quot;lag_behind_master&quot; in DBIx::Class::Storage::DBI setting</p> <h3>is_replicating</h3>
<p>returns true if all replicants return true for &quot;is_replicating&quot; in DBIx::Class::Storage::DBI</p> <h3>connect_call_datetime_setup</h3>
<p>calls &quot;connect_call_datetime_setup&quot; in DBIx::Class::Storage::DBI for all storages</p> <h3>connect_call_rebase_sqlmaker</h3>
<p>calls &quot;connect_call_rebase_sqlmaker&quot; in DBIx::Class::Storage::DBI for all storages</p> <h2>GOTCHAS</h2>
<p>Due to the fact that replicants can lag behind a master, you must take care to make sure you use one of the methods to force read queries to a master should you need realtime data integrity. For example, if you insert a row, and then immediately re-read it from the database (say, by doing $result-&gt;discard_changes) or you insert a row and then immediately build a query that expects that row to be an item, you should force the master to handle reads. Otherwise, due to the lag, there is no certainty your data will be in the expected state.</p>
<p>For data integrity, all transactions automatically use the master storage for all read and write queries. Using a transaction is the preferred and recommended method to force the master to handle all read queries.</p>
<p>Otherwise, you can force a single query to use the master with the 'force_pool' attribute:</p>

<pre>  my $result = $resultset-&gt;search(undef, {force_pool=&gt;'master'})-&gt;find($pk);
</pre>
<p>This attribute will safely be ignored by non replicated storages, so you can use the same code for both types of systems.</p>
<p>Lastly, you can use the &quot;execute_reliably&quot; method, which works very much like a transaction.</p>
<p>For debugging, you can turn replication on/off with the methods &quot;set_reliable_storage&quot; and &quot;set_balanced_storage&quot;, however this operates at a global level and is not suitable if you have a shared Schema object being used by multiple processes, such as on a web application server. You can get around this limitation by using the Schema clone method.</p>

<pre>  my $new_schema = $schema-&gt;clone;
  $new_schema-&gt;set_reliable_storage;
  ## $new_schema will use only the Master storage for all reads/writes while
  ## the $schema object will use replicated storage.
</pre> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
