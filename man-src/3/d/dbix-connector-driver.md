---
title: "DBIx::Connector::Driver(3)"
name: "dbix-connector-driver"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-connector-driver/"
description: "DBIx::Connector::Driver – Database-specific connection interface"
---

<p>DBIx::Connector::Driver – Database-specific connection interface</p> <h2>DESCRIPTION</h2>
<p>Some of the things that DBIx::Connector does are implemented differently by different drivers, or the official interface provided by the DBI may not be implemented for a particular driver. The driver-specific code therefore is encapsulated in this separate driver class.</p>
<p>Most of the DBI drivers work uniformly, so in most cases the implementation provided here in DBIx::Connector::Driver will work just fine. It's only when something is different that a driver subclass needs to be added. In such a case, the subclass's name is the same as the DBI driver. For example the driver for DBD::Pg is DBIx::Connector::Driver::Pg and the driver for DBD::mysql is DBIx::Connector::Driver::mysql.</p>
<p>If you're just a user of DBIx::Connector, you can ignore the driver classes. DBIx::Connector uses them internally to do its magic, so you needn't worry about them.</p> <h2>INTERFACE</h2>
<p>In case you need to implement a driver, here's the interface you can modify.</p> <h3>Constructor</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $driver = DBIx::Connector::Driver-&gt;new( $driver );
</pre>
<p>Constructs and returns a driver object. Each driver class is implemented as a singleton, so the same driver object is always returned for the same driver. The &quot;driver&quot; parameter should be a Perl DBI driver name, such as &quot;Pg&quot; for DBD::Pg or &quot;SQLite&quot; for DBD::SQLite. If a subclass has been defined for $driver, then the object will be of that class. Otherwise it will be an instance of the driver base class.</p> <h3>Instance Methods</h3>
<p><i>&quot;ping&quot;</i><i></i></p>

<pre>  $driver-&gt;ping($dbh);
</pre>
<p>Calls &quot;$dbh-&gt;ping&quot;. Override if for some reason the DBI driver doesn't do it right.</p>
<p><i>&quot;begin_work&quot;</i><i></i></p>

<pre>  $driver-&gt;begin_work($dbh);
</pre>
<p>Calls &quot;$dbh-&gt;begin_work&quot;. Override if for some reason the DBI driver doesn't do it right.</p>
<p><i>&quot;commit&quot;</i><i></i></p>

<pre>  $driver-&gt;commit($dbh);
</pre>
<p>Calls &quot;$dbh-&gt;commit&quot;. Override if for some reason the DBI driver doesn't do it right.</p>
<p><i>&quot;rollback&quot;</i><i></i></p>

<pre>  $driver-&gt;rollback($dbh);
</pre>
<p>Calls &quot;$dbh-&gt;rollback&quot;. Override if for some reason the DBI driver doesn't do it right.</p>
<p><i>&quot;savepoint&quot;</i><i></i></p>

<pre>  $driver-&gt;savepoint($dbh, $name);
</pre>
<p>A no-op. Override if your database does in fact support savepoints. The driver subclass should create a savepoint with the given $name. See the implementations in DBIx::Connector::Driver::Pg and DBIx::Connector::Driver::Oracle for examples.</p>
<p><i>&quot;release&quot;</i><i></i></p>

<pre>  $driver-&gt;release($dbh, $name);
</pre>
<p>A no-op. Override if your database does in fact support savepoints. The driver subclass should release the savepoint with the given $name. See the implementations in DBIx::Connector::Driver::Pg and DBIx::Connector::Driver::Oracle for examples.</p>
<p><i>&quot;rollback_to&quot;</i><i></i></p>

<pre>  $driver-&gt;rollback_to($dbh, $name);
</pre>
<p>A no-op. Override if your database does in fact support savepoints. The driver subclass should rollback to the savepoint with the given $name. See the implementations in DBIx::Connector::Driver::Pg and DBIx::Connector::Driver::Oracle for examples.</p> <h2>AUTHORS</h2>
<p>This module was written by:</p>
<dl> 
<dt>David E. Wheeler &lt;david@kineticode.com&gt;</dt> 

</dl>
<p>It is based on code written by:</p>
<dl> 
<dt>Matt S. Trout &lt;mst@shadowcatsystems.co.uk&gt;</dt> 
 
<dt>Peter Rabbitson &lt;rabbit+dbic@rabbit.us&gt;</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2009-2013 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
