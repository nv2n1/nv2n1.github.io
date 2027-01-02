---
title: "Apache::Session::Browseable::Store::Cassandra(3)"
name: "apache-session-browseable-store-cassandra"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-browseable-store-cassandra/"
description: "Apache::Session::Browseable::Store::Cassandra – Store persistent data in a Cassandra database"
---

<p>Apache::Session::Browseable::Store::Cassandra – Store persistent data in a Cassandra database</p> <h2>SYNOPSIS</h2>
<pre><code>  use Apache::Session::Browseable::Store::Cassandra;
  
  my $store = new Apache::Session::Browseable::Store::Cassandra;
  
  $store-&gt;insert($ref);
  $store-&gt;update($ref);
  $store-&gt;materialize($ref);
  $store-&gt;remove($ref);</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Browseable::Store::Cassandra fulfills the storage interface of Apache::Session. Session data is stored in a Cassandra database.</p> <h2>SCHEMA</h2>
<p>To use this module, you will need at least these columns in a table called 'sessions':</p>

<pre>  id text
  a_session text
</pre>
<p>To create this schema, you can execute this command using cqlsh:</p>

<pre>  CREATE TABLE sessions (
     id text PRIMARY KEY,
     a_session text
  );
</pre> <h2>CONFIGURATION</h2>
<p>The module must know what datasource, username, and password to use when connecting to the database. These values can be set using the options hash (see Apache::Session documentation). The options are DataSource, UserName, and Password.</p>
<p>Example:</p>

<pre> tie %hash, 'Apache::Session::Cassandra', $id, {
     DataSource =&gt; 'dbi:Cassandra:host=localhost;keyspace=llng',
     UserName   =&gt; 'database_user',
     Password   =&gt; 'K00l'
 };
</pre>
<p>Instead, you may pass in an already-opened DBI handle to your database.</p>

<pre> tie %hash, 'Apache::Session::Cassandra', $id, {
     Handle =&gt; $dbh
 };
</pre> <h2>SEE ALSO</h2>
<p>Apache::Session, Apache::Session::Store::DBI</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C):</p>
<dl> 
<dt>2009-2025 by Xavier Guimard</dt> 
 
<dt>2013-2025 by Clément Oudot</dt> 
 
<dt>2019-2025 by Maxime Besson</dt> 
 
<dt>2013-2025 by Worteks</dt> 
 
<dt>2023-2025 by Linagora</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
