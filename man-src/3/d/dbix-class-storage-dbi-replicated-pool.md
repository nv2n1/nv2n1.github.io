---
title: "DBIx::Class::Storage::DBI::Replicated::Pool(3)"
name: "dbix-class-storage-dbi-replicated-pool"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-replicated-pool/"
description: "DBIx::Class::Storage::DBI::Replicated::Pool – Manage a pool of replicants"
---

<p>DBIx::Class::Storage::DBI::Replicated::Pool – Manage a pool of replicants</p> <h2>SYNOPSIS</h2>
<p>This class is used internally by DBIx::Class::Storage::DBI::Replicated. You shouldn't need to create instances of this class.</p><h2>DESCRIPTION</h2>
<p>In a replicated storage type, there is at least one replicant to handle the read-only traffic. The Pool class manages this replicant, or list of replicants, and gives some methods for querying information about their status.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h3>maximum_lag ($num)</h3>
<p>This is a number which defines the maximum allowed lag returned by the &quot;lag_behind_master&quot; in DBIx::Class::Storage::DBI method. The default is 0. In general, this should return a larger number when the replicant is lagging behind its master, however the implementation of this is database specific, so don't count on this number having a fixed meaning. For example, MySQL will return a number of seconds that the replicating database is lagging.</p> <h3>last_validated</h3>
<p>This is an integer representing a time since the last time the replicants were validated. It's nothing fancy, just an integer provided via the perl time built-in.</p> <h3>replicant_type ($classname)</h3>
<p>Base class used to instantiate replicants that are in the pool. Unless you need to subclass DBIx::Class::Storage::DBI::Replicated::Replicant you should just leave this alone.</p> <h3>replicants</h3>
<p>A hashref of replicant, with the key being the dsn and the value returning the actual replicant storage. For example, if the $dsn element is something like:</p>

<pre>  &quot;dbi:SQLite:dbname=dbfile&quot;
</pre>
<p>You could access the specific replicant via:</p>

<pre>  $schema-&gt;storage-&gt;replicants-&gt;{'dbname=dbfile'}
</pre>
<p>This attributes also supports the following helper methods:</p>
<dl> 
<dt>set_replicant($key=&gt;$storage)</dt> 
<dd>Pushes a replicant onto the HashRef under $key</dd> 
<dt>get_replicant($key)</dt> 
<dd>Retrieves the named replicant</dd> 
<dt>has_replicants</dt> 
<dd>Returns true if the Pool defines replicants.</dd> 
<dt>num_replicants</dt> 
<dd>The number of replicants in the pool</dd> 
<dt>delete_replicant ($key)</dt> 
<dd>Removes the replicant under $key from the pool</dd>
</dl> <h3>master</h3>
<p>Reference to the master Storage.</p> <h2>METHODS</h2>
<p>This class defines the following methods.</p> <h3>connect_replicants ($schema, Array[$connect_info])</h3>
<p>Given an array of $dsn or connect_info structures suitable for connected to a database, create an DBIx::Class::Storage::DBI::Replicated::Replicant object and store it in the &quot;replicants&quot; attribute.</p> <h3>connect_replicant ($schema, $connect_info)</h3>
<p>Given a schema object and a hashref of $connect_info, connect the replicant and return it.</p> <h3>_safely_ensure_connected ($replicant)</h3>
<p>The standard ensure_connected method with throw an exception should it fail to connect. For the master database this is desirable, but since replicants are allowed to fail, this behavior is not desirable. This method wraps the call to ensure_connected in an eval in order to catch any generated errors. That way a slave can go completely offline (e.g. the box itself can die) without bringing down your entire pool of databases.</p> <h3>_safely ($replicant, $name, $code)</h3>
<p>Execute $code for operation $name catching any exceptions and printing an error message to the &quot;&lt;$replicant-&quot;debugobj&gt;&gt;.</p>
<p>Returns 1 on success and undef on failure.</p> <h3>connected_replicants</h3>
<p>Returns true if there are connected replicants. Actually is overloaded to return the number of replicants. So you can do stuff like:</p>

<pre>  if( my $num_connected = $storage-&gt;has_connected_replicants ) {
    print &quot;I have $num_connected connected replicants&quot;;
  } else {
    print &quot;Sorry, no replicants.&quot;;
  }
</pre>
<p>This method will actually test that each replicant in the &quot;replicants&quot; hashref is actually connected, try not to hit this 10 times a second.</p> <h3>active_replicants</h3>
<p>This is an array of replicants that are considered to be active in the pool. This does not check to see if they are connected, but if they are not, DBIC should automatically reconnect them for us when we hit them with a query.</p> <h3>all_replicants</h3>
<p>Just a simple array of all the replicant storages. No particular order to the array is given, nor should any meaning be derived.</p> <h3>validate_replicants</h3>
<p>This does a check to see if 1) each replicate is connected (or reconnectable), 2) that is -&gt;is_replicating, and 3) that it is not exceeding the lag amount defined by &quot;maximum_lag&quot;. Replicants that fail any of these tests are set to inactive, and thus removed from the replication pool.</p>
<p>This tests &quot;all_replicants&quot;, since a replicant that has been previous marked as inactive can be reactivated should it start to pass the validation tests again.</p>
<p>See DBIx::Class::Storage::DBI for more about checking if a replicating connection is not following a master or is lagging.</p>
<p>Calling this method will generate queries on the replicant databases so it is not recommended that you run them very often.</p>
<p>This method requires that your underlying storage engine supports some sort of native replication mechanism. Currently only MySQL native replication is supported. Your patches to make other replication types work are welcomed.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
