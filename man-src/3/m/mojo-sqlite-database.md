---
title: "Mojo::SQLite::Database(3)"
name: "mojo-sqlite-database"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-sqlite-database/"
description: "Mojo::SQLite::Database – Database"
---

<p>Mojo::SQLite::Database – Database</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::SQLite::Database;
  my $db = Mojo::SQLite::Database-&gt;new(sqlite =&gt; $sql, dbh =&gt; $dbh);
  $db-&gt;query('select * from foo')
    -&gt;hashes-&gt;map(sub { $_-&gt;{bar} })-&gt;join("\n")-&gt;say;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::SQLite::Database is a container for DBD::SQLite database handles used by Mojo::SQLite.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::SQLite::Database implements the following attributes.</p> <h3>dbh</h3>
<pre>  my $dbh = $db-&gt;dbh;
  $db     = $db-&gt;dbh($dbh);
</pre>
<p>DBD::SQLite database handle used for all queries.</p>

<pre>  # Use DBI utility methods
  my $quoted = $db-&gt;dbh-&gt;quote_identifier('foo.bar');
</pre> <h3>results_class</h3>
<pre>  my $class = $db-&gt;results_class;
  $db       = $db-&gt;results_class('MyApp::Results');
</pre>
<p>Class to be used by &quot;query&quot;, defaults to Mojo::SQLite::Results. Note that this class needs to have already been loaded before &quot;query&quot; is called.</p> <h3>sqlite</h3>
<pre>  my $sql = $db-&gt;sqlite;
  $db     = $db-&gt;sqlite(Mojo::SQLite-&gt;new);
</pre>
<p>Mojo::SQLite object this database belongs to.</p> <h2>METHODS</h2>
<p>Mojo::SQLite::Database inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>begin</h3>
<pre>  my $tx = $db-&gt;begin;
  my $tx = $db-&gt;begin('exclusive');
</pre>
<p>Begin transaction and return Mojo::SQLite::Transaction object, which will automatically roll back the transaction unless &quot;commit&quot; in Mojo::SQLite::Transaction has been called before it is destroyed.</p>

<pre>  # Insert rows in a transaction
  eval {
    my $tx = $db-&gt;begin;
    $db-&gt;insert('frameworks', {name =&gt; 'Catalyst'});
    $db-&gt;insert('frameworks', {name =&gt; 'Mojolicious'});
    $tx-&gt;commit;
  };
  say $@ if $@;
</pre>
<p>A transaction locking behavior of &quot;deferred&quot;, &quot;immediate&quot;, or &quot;exclusive&quot; may optionally be passed; the default in DBD::SQLite is currently &quot;immediate&quot;. See &quot;Transaction and Database Locking&quot; in DBD::SQLite and &lt;https://sqlite.org/lang_transaction.html&gt; for more details.</p> <h3>delete</h3>
<pre>  my $results = $db-&gt;delete($table, \%where);
</pre>
<p>Generate a &quot;DELETE&quot; statement with &quot;abstract&quot; in Mojo::SQLite (usually an SQL::Abstract::Pg object) and execute it with &quot;query&quot;. You can also append a callback for API compatibility with Mojo::Pg; the query is still executed in a blocking manner.</p>

<pre>  $db-&gt;delete(some_table =&gt; sub ($db, $err, $results) {
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>Use all the same argument variations you would pass to the &quot;delete&quot; method of SQL::Abstract.</p>

<pre>  # &quot;delete from some_table&quot;
  $db-&gt;delete('some_table');
  # &quot;delete from some_table where foo = 'bar'&quot;
  $db-&gt;delete('some_table', {foo =&gt; 'bar'});
  # &quot;delete from some_table where foo like '%test%'&quot;
  $db-&gt;delete('some_table', {foo =&gt; {-like =&gt; '%test%'}});
</pre> <h3>delete_p</h3>
<pre>  my $promise = $db-&gt;delete_p($table, \%where, \%options);
</pre>
<p>Same as &quot;delete&quot; but returns a Mojo::Promise object instead of accepting a callback. For API compatibility with Mojo::Pg; the query is still executed in a blocking manner.</p>

<pre>  $db-&gt;delete_p('some_table')-&gt;then(sub ($results) {
    ...
  })-&gt;catch(sub ($err) {
    ...
  })-&gt;wait;
</pre> <h3>disconnect</h3>
<pre>  $db-&gt;disconnect;
</pre>
<p>Disconnect &quot;dbh&quot; and prevent it from getting reused.</p> <h3>insert</h3>
<pre>  my $results = $db-&gt;insert($table, \@values || \%fieldvals, \%options);
</pre>
<p>Generate an &quot;INSERT&quot; statement with &quot;abstract&quot; in Mojo::SQLite (usually an SQL::Abstract::Pg object) and execute it with &quot;query&quot;. You can also append a callback for API compatibility with Mojo::Pg; the query is still executed in a blocking manner.</p>

<pre>  $db-&gt;insert(some_table =&gt; {foo =&gt; 'bar'} =&gt; sub ($db, $err, $results) {
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>Use all the same argument variations you would pass to the &quot;insert&quot; method of SQL::Abstract.</p>

<pre>  # &quot;insert into some_table (foo, baz) values ('bar', 'yada')&quot;
  $db-&gt;insert('some_table', {foo =&gt; 'bar', baz =&gt; 'yada'});
</pre> <h3>insert_p</h3>
<pre>  my $promise = $db-&gt;insert_p($table, \@values || \%fieldvals, \%options);
</pre>
<p>Same as &quot;insert&quot; but returns a Mojo::Promise object instead of accepting a callback. For API compatibility with Mojo::Pg; the query is still executed in a blocking manner.</p>

<pre>  $db-&gt;insert_p(some_table =&gt; {foo =&gt; 'bar'})-&gt;then(sub ($results) {
    ...
  })-&gt;catch(sub ($err) {
    ...
  })-&gt;wait;
</pre> <h3>ping</h3>
<pre>  my $bool = $db-&gt;ping;
</pre>
<p>Check database connection.</p> <h3>query</h3>
<pre>  my $results = $db-&gt;query('select * from foo');
  my $results = $db-&gt;query('insert into foo values (?, ?, ?)', @values);
  my $results = $db-&gt;query('select ? as img', {type =&gt; SQL_BLOB, value =&gt; slurp 'img.jpg'});
  my $results = $db-&gt;query('select ? as foo', {json =&gt; {bar =&gt; 'baz'}});
</pre>
<p>Execute a blocking SQL &lt;http://www.postgresql.org/docs/current/static/sql.html&gt; statement and return a results object based on &quot;results_class&quot; (which is usually Mojo::SQLite::Results) with the query results. The DBD::SQLite statement handle will be automatically reused when it is not active anymore, to increase the performance of future queries. You can also append a callback for API compatibility with Mojo::Pg; the query is still executed in a blocking manner.</p>

<pre>  $db-&gt;query('insert into foo values (?, ?, ?)' =&gt; @values =&gt; sub ($db, $err, $results) {
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>Hash reference arguments containing &quot;type&quot; and &quot;value&quot; elements will use the specified bind type for the parameter, using types from &quot;DBI Constants&quot; in DBI; see &quot;Blobs&quot; in DBD::SQLite and the subsequent section for more information.</p>
<p>Hash reference arguments containing a value named &quot;json&quot; or &quot;-json&quot; will be encoded to JSON text &lt;http://sqlite.org/json1.html&gt; with &quot;to_json&quot; in Mojo::JSON. To accomplish the reverse, you can use the method &quot;expand&quot; in Mojo::SQLite::Results to decode JSON text fields to Perl values with &quot;from_json&quot; in Mojo::JSON.</p>

<pre>  # &quot;I ♥ SQLite!&quot;
  $db-&gt;query('select ? as foo', {json =&gt; {bar =&gt; 'I ♥ SQLite!'}})
    -&gt;expand(json =&gt; 'foo')-&gt;hash-&gt;{foo}{bar};
</pre> <h3>query_p</h3>
<pre>  my $promise = $db-&gt;query_p('SELECT * FROM foo');
</pre>
<p>Same as &quot;query&quot; but returns a Mojo::Promise object instead of accepting a callback. For API compatibility with Mojo::Pg; the query is still executed in a blocking manner.</p>

<pre>  $db-&gt;query_p('INSERT INTO foo VALUES (?, ?, ?)' =&gt; @values)-&gt;then(sub ($results) {
    ...
  })-&gt;catch(sub ($err) {
    ...
  })-&gt;wait;
</pre> <h3>select</h3>
<pre>  my $results = $db-&gt;select($source, $fields, $where, $order);
</pre>
<p>Generate a &quot;SELECT&quot; statement with &quot;abstract&quot; in Mojo::SQLite (usually an SQL::Abstract::Pg object) and execute it with &quot;query&quot;. You can also append a callback for API compatibility with Mojo::Pg; the query is still executed in a blocking manner.</p>

<pre>  $db-&gt;select(some_table =&gt; ['foo'] =&gt; {bar =&gt; 'yada'} =&gt; sub ($db, $err, $results) {
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>Use all the same argument variations you would pass to the &quot;select&quot; method of SQL::Abstract.</p>

<pre>  # &quot;select * from some_table&quot;
  $db-&gt;select('some_table');
  # &quot;select id, foo from some_table&quot;
  $db-&gt;select('some_table', ['id', 'foo']);
  # &quot;select * from some_table where foo = 'bar'&quot;
  $db-&gt;select('some_table', undef, {foo =&gt; 'bar'});
  # &quot;select * from some_table where foo = 'bar' order by id desc&quot;
  $db-&gt;select('some_table', undef, {foo =&gt; 'bar'}, {-desc =&gt; 'id'});
  # &quot;select * from some_table where foo like '%test%'&quot;
  $db-&gt;select('some_table', undef, {foo =&gt; {-like =&gt; '%test%'}});
</pre> <h3>select_p</h3>
<pre>  my $promise = $db-&gt;select_p($source, $fields, $where, \%options);
</pre>
<p>Same as &quot;select&quot; but returns a Mojo::Promise object instead of accepting a callback. For API compatibility with Mojo::Pg; the query is still executed in a blocking manner.</p>

<pre>  $db-&gt;select_p(some_table =&gt; ['foo'] =&gt; {bar =&gt; 'yada'})-&gt;then(sub ($results) {
    ...
  })-&gt;catch(sub ($err) {
    ...
  })-&gt;wait;
</pre> <h3>tables</h3>
<pre>  my $tables = $db-&gt;tables;
</pre>
<p>Return table and view names for this database, that are visible to the current user and not internal, as an array reference. Names will be quoted and prefixed by a schema name of &quot;main&quot; for standard tables, &quot;temp&quot; for temporary tables, and the appropriate schema name for attached databases &lt;http://sqlite.org/lang_attach.html&gt;.</p>

<pre>  # Names of all tables
  say for @{$db-&gt;tables};
</pre> <h3>update</h3>
<pre>  my $results = $db-&gt;update($table, \%fieldvals, \%where);
</pre>
<p>Generate an &quot;UPDATE&quot; statement with &quot;abstract&quot; in Mojo::SQLite (usually an SQL::Abstract::Pg object) and execute it with &quot;query&quot;. You can also append a callback for API compatibility with Mojo::Pg; the query is still executed in a blocking manner.</p>

<pre>  $db-&gt;update(some_table =&gt; {foo =&gt; 'baz'} =&gt; {foo =&gt; 'bar'} =&gt; sub ($db, $err, $results) {
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>Use all the same argument variations you would pass to the &quot;update&quot; method of SQL::Abstract.</p>

<pre>  # &quot;update some_table set foo = 'bar' where id = 23&quot;
  $db-&gt;update('some_table', {foo =&gt; 'bar'}, {id =&gt; 23});
  # &quot;update some_table set foo = 'bar' where foo like '%test%'&quot;
  $db-&gt;update('some_table', {foo =&gt; 'bar'}, {foo =&gt; {-like =&gt; '%test%'}});
</pre> <h3>update_p</h3>
<pre>  my $promise = $db-&gt;update_p($table, \%fieldvals, \%where, \%options);
</pre>
<p>Same as &quot;update&quot; but returns a Mojo::Promise object instead of accepting a callback. For API compatibility with Mojo::Pg; the query is still executed in a blocking manner.</p>

<pre>  $db-&gt;update_p(some_table =&gt; {foo =&gt; 'baz'} =&gt; {foo =&gt; 'bar'})-&gt;then(sub ($results) {
    ...
  })-&gt;catch(sub ($err) {
    ...
  })-&gt;wait;
</pre> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Mojo::SQLite</p>
