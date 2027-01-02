---
title: "Mojo::Pg::Database(3)"
name: "mojo-pg-database"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-pg-database/"
description: "Mojo::Pg::Database – Database"
---

<p>Mojo::Pg::Database – Database</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Pg::Database;
  my $db = Mojo::Pg::Database-&gt;new(pg =&gt; $pg, dbh =&gt; $dbh);
  $db-&gt;query('SELECT * FROM foo') -&gt;hashes-&gt;map(sub { $_-&gt;{bar} })-&gt;join("\n")-&gt;say;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Pg::Database is a container for DBD::Pg database handles used by Mojo::Pg.</p> <h2>EVENTS</h2>
<p>Mojo::Pg::Database inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>close</h3>
<pre>  $db-&gt;on(close =&gt; sub ($db) {
    ...
  });
</pre>
<p>Emitted when the database connection gets closed while waiting for notifications.</p> <h3>notification</h3>
<pre>  $db-&gt;on(notification =&gt; sub ($db, $name, $pid, $payload) {
    ...
  });
</pre>
<p>Emitted when a notification has been received.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Pg::Database implements the following attributes.</p> <h3>dbh</h3>
<pre>  my $dbh = $db-&gt;dbh;
  $db     = $db-&gt;dbh($dbh);
</pre>
<p>DBD::Pg database handle used for all queries.</p>

<pre>  # Use DBI utility methods
  my $quoted = $db-&gt;dbh-&gt;quote_identifier('foo.bar');
</pre> <h3>pg</h3>
<pre>  my $pg = $db-&gt;pg;
  $db    = $db-&gt;pg(Mojo::Pg-&gt;new);
</pre>
<p>Mojo::Pg object this database belongs to. Note that this attribute is weakened.</p> <h3>results_class</h3>
<pre>  my $class = $db-&gt;results_class;
  $db       = $db-&gt;results_class('MyApp::Results');
</pre>
<p>Class to be used by &quot;query&quot;, defaults to Mojo::Pg::Results. Note that this class needs to have already been loaded before &quot;query&quot; is called.</p> <h2>METHODS</h2>
<p>Mojo::Pg::Database inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>begin</h3>
<pre>  my $tx = $db-&gt;begin;
</pre>
<p>Begin transaction and return Mojo::Pg::Transaction object, which will automatically roll back the transaction unless &quot;commit&quot; in Mojo::Pg::Transaction has been called before it is destroyed.</p>

<pre>  # Insert rows in a transaction
  eval {
    my $tx = $db-&gt;begin;
    $db-&gt;insert('frameworks', {name =&gt; 'Catalyst'});
    $db-&gt;insert('frameworks', {name =&gt; 'Mojolicious'});
    $tx-&gt;commit;
  };
  say $@ if $@;
</pre> <h3>delete</h3>
<pre>  my $results = $db-&gt;delete($table, \%where, \%options);
</pre>
<p>Generate a &quot;DELETE&quot; statement with &quot;abstract&quot; in Mojo::Pg (usually an SQL::Abstract::Pg object) and execute it with &quot;query&quot;. You can also append a callback to perform operations non-blocking.</p>

<pre>  $db-&gt;delete(some_table =&gt; sub ($db, $err, $results) {
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>Use all the same argument variations you would pass to the &quot;delete&quot; method of SQL::Abstract.</p>

<pre>  # &quot;DELETE FROM some_table&quot;
  $db-&gt;delete('some_table');
  # &quot;DELETE FROM some_table WHERE foo = 'bar'&quot;
  $db-&gt;delete('some_table', {foo =&gt; 'bar'});
  # &quot;DELETE from some_table WHERE foo LIKE '%test%'&quot;
  $db-&gt;delete('some_table', {foo =&gt; {-like =&gt; '%test%'}});
  # &quot;DELETE FROM some_table WHERE foo = 'bar' RETURNING id&quot;
  $db-&gt;delete('some_table', {foo =&gt; 'bar'}, {returning =&gt; 'id'});
</pre> <h3>delete_p</h3>
<pre>  my $promise = $db-&gt;delete_p($table, \%where, \%options);
</pre>
<p>Same as &quot;delete&quot;, but performs all operations non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $db-&gt;delete_p('some_table')-&gt;then(sub ($results) {
    ...
  })-&gt;catch(sub ($err) {
    ...
  })-&gt;wait;
</pre> <h3>disconnect</h3>
<pre>  $db-&gt;disconnect;
</pre>
<p>Disconnect &quot;dbh&quot; and prevent it from getting reused.</p> <h3>dollar_only</h3>
<pre>  $db = $db-&gt;dollar_only;
</pre>
<p>Activate &quot;pg_placeholder_dollaronly&quot; for next &quot;query&quot; call and allow &quot;?&quot; to be used as an operator.</p>

<pre>  # Check for a key in a JSON document
  $db-&gt;dollar_only-&gt;query('SELECT * FROM foo WHERE bar ? $1', 'baz')
    -&gt;expand-&gt;hashes-&gt;map(sub { $_-&gt;{bar}{baz} })-&gt;join(&quot;\n&quot;)-&gt;say;
</pre> <h3>insert</h3>
<pre>  my $results = $db-&gt;insert($table, \@values || \%fieldvals, \%options);
</pre>
<p>Generate an &quot;INSERT&quot; statement with &quot;abstract&quot; in Mojo::Pg (usually an SQL::Abstract::Pg object) and execute it with &quot;query&quot;. You can also append a callback to perform operations non-blocking.</p>

<pre>  $db-&gt;insert(some_table =&gt; {foo =&gt; 'bar'} =&gt; sub ($db, $err, $results) {
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>Use all the same argument variations you would pass to the &quot;insert&quot; method of SQL::Abstract.</p>

<pre>  # &quot;INSERT INTO some_table (foo, baz) VALUES ('bar', 'yada')&quot;
  $db-&gt;insert('some_table', {foo =&gt; 'bar', baz =&gt; 'yada'});
  # &quot;INSERT INTO some_table (foo) VALUES ({1,2,3})&quot;
  $db-&gt;insert('some_table', {foo =&gt; [1, 2, 3]});
  # &quot;INSERT INTO some_table (foo) VALUES ('bar') RETURNING id&quot;
  $db-&gt;insert('some_table', {foo =&gt; 'bar'}, {returning =&gt; 'id'});
  # &quot;INSERT INTO some_table (foo) VALUES ('bar') RETURNING id, foo&quot;
  $db-&gt;insert('some_table', {foo =&gt; 'bar'}, {returning =&gt; ['id', 'foo']});
</pre>
<p>As well as some PostgreSQL specific extensions added by SQL::Abstract::Pg.</p>

<pre>  # &quot;INSERT INTO some_table (foo) VALUES ('{&quot;test&quot;:23}')&quot;
  $db-&gt;insert('some_table', {foo =&gt; {-json =&gt; {test =&gt; 23}}});
  # &quot;INSERT INTO some_table (foo) VALUES ('bar') ON CONFLICT DO NOTHING&quot;
  $db-&gt;insert('some_table', {foo =&gt; 'bar'}, {on_conflict =&gt; undef});
</pre>
<p>Including operations commonly referred to as &quot;upsert&quot;.</p>

<pre>  # &quot;INSERT INTO t (a) VALUES ('b') ON CONFLICT (a) DO UPDATE SET a = 'c'&quot;
  $db-&gt;insert('t', {a =&gt; 'b'}, {on_conflict =&gt; [a =&gt; {a =&gt; 'c'}]});
  # &quot;INSERT INTO t (a, b) VALUES ('c', 'd') ON CONFLICT (a, b) DO UPDATE SET a = 'e'&quot;
  $db-&gt;insert('t', {a =&gt; 'c', b =&gt; 'd'}, {on_conflict =&gt; [['a', 'b'] =&gt; {a =&gt; 'e'}]});
</pre> <h3>insert_p</h3>
<pre>  my $promise = $db-&gt;insert_p($table, \@values || \%fieldvals, \%options);
</pre>
<p>Same as &quot;insert&quot;, but performs all operations non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $db-&gt;insert_p(some_table =&gt; {foo =&gt; 'bar'})-&gt;then(sub ($results) {
    ...
  })-&gt;catch(sub ($err) {
    ...
  })-&gt;wait;
</pre> <h3>is_listening</h3>
<pre>  my $bool = $db-&gt;is_listening;
</pre>
<p>Check if &quot;dbh&quot; is listening for notifications.</p> <h3>listen</h3>
<pre>  $db = $db-&gt;listen('foo');
</pre>
<p>Subscribe to a channel and receive &quot;notification&quot; events when the Mojo::IOLoop event loop is running.</p> <h3>notify</h3>
<pre>  $db = $db-&gt;notify('foo');
  $db = $db-&gt;notify(foo =&gt; 'bar');
</pre>
<p>Notify a channel.</p> <h3>pid</h3>
<pre>  my $pid = $db-&gt;pid;
</pre>
<p>Return the process id of the backend server process.</p> <h3>ping</h3>
<pre>  my $bool = $db-&gt;ping;
</pre>
<p>Check database connection.</p> <h3>query</h3>
<pre>  my $results = $db-&gt;query('SELECT * FROM foo');
  my $results = $db-&gt;query('INSERT INTO foo VALUES (?, ?, ?)', @values);
  my $results = $db-&gt;query('SELECT ?::JSON AS foo', {-json =&gt; {bar =&gt; 'baz'}});
</pre>
<p>Execute a blocking SQL &lt;http://www.postgresql.org/docs/current/static/sql.html&gt; statement and return a results object based on &quot;results_class&quot; (which is usually Mojo::Pg::Results) with the query results. The DBD::Pg statement handle will be automatically reused when it is not active anymore, to increase the performance of future queries. You can also append a callback to perform operations non-blocking.</p>

<pre>  $db-&gt;query('INSERT INTO foo VALUES (?, ?, ?)' =&gt; @values =&gt; sub ($db, $err, $results) {
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>Hash reference arguments containing a value named &quot;-json&quot; or &quot;json&quot; will be encoded to JSON text with &quot;to_json&quot; in Mojo::JSON. To accomplish the reverse, you can use the method &quot;expand&quot; in Mojo::Pg::Results, which automatically decodes all fields of the types &quot;json&quot; and &quot;jsonb&quot; with &quot;from_json&quot; in Mojo::JSON to Perl values.</p>

<pre>  # &quot;I ♥ Mojolicious!&quot;
  $db-&gt;query('SELECT ?::JSONB AS foo', {-json =&gt; {bar =&gt; 'I ♥ Mojolicious!'}}) -&gt;expand-&gt;hash-&gt;{foo}{bar};
</pre>
<p>Hash reference arguments containing values named &quot;type&quot; and &quot;value&quot; can be used to bind specific DBD::Pg data types to placeholders.</p>

<pre>  # Insert binary data
  use DBD::Pg ':pg_types';
  $db-&gt;query('INSERT INTO bar VALUES (?)', {type =&gt; PG_BYTEA, value =&gt; $bytes});
</pre> <h3>query_p</h3>
<pre>  my $promise = $db-&gt;query_p('SELECT * FROM foo');
</pre>
<p>Same as &quot;query&quot;, but performs all operations non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $db-&gt;query_p('INSERT INTO foo VALUES (?, ?, ?)' =&gt; @values)-&gt;then(sub ($results) {
    ...
  })-&gt;catch(sub ($err) {
    ...
  })-&gt;wait;
</pre> <h3>select</h3>
<pre>  my $results = $db-&gt;select($source, $fields, $where, \%options);
</pre>
<p>Generate a &quot;SELECT&quot; statement with &quot;abstract&quot; in Mojo::Pg (usually an SQL::Abstract::Pg object) and execute it with &quot;query&quot;. You can also append a callback to perform operations non-blocking.</p>

<pre>  $db-&gt;select(some_table =&gt; ['foo'] =&gt; {bar =&gt; 'yada'} =&gt; sub ($db, $err, $results) {
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>Use all the same argument variations you would pass to the &quot;select&quot; method of SQL::Abstract.</p>

<pre>  # &quot;SELECT * FROM some_table&quot;
  $db-&gt;select('some_table');
  # &quot;SELECT id, foo FROM some_table&quot;
  $db-&gt;select('some_table', ['id', 'foo']);
  # &quot;SELECT * FROM some_table WHERE foo = 'bar'&quot;
  $db-&gt;select('some_table', undef, {foo =&gt; 'bar'});
  # &quot;SELECT * FROM some_table WHERE foo LIKE '%test%'&quot;
  $db-&gt;select('some_table', undef, {foo =&gt; {-like =&gt; '%test%'}});
</pre>
<p>As well as some PostgreSQL specific extensions added by SQL::Abstract::Pg.</p>

<pre>  # &quot;SELECT * FROM foo JOIN bar ON (bar.foo_id = foo.id)&quot;
  $db-&gt;select(['foo', ['bar', foo_id =&gt; 'id']]);
  # &quot;SELECT * FROM foo LEFT JOIN bar ON (bar.foo_id = foo.id)&quot;
  $db-&gt;select(['foo', [-left =&gt; 'bar', foo_id =&gt; 'id']]);
  # &quot;SELECT foo AS bar FROM some_table&quot;
  $db-&gt;select('some_table', [[foo =&gt; 'bar']]);
  # &quot;SELECT * FROM some_table WHERE foo = '[1,2,3]'&quot;
  $db-&gt;select('some_table', '*', {foo =&gt; {'=' =&gt; {-json =&gt; [1, 2, 3]}}});
  # &quot;SELECT EXTRACT(EPOCH FROM foo) AS foo, bar FROM some_table&quot;
  $db-&gt;select('some_table', [\'extract(epoch from foo) AS foo', 'bar']);
  # &quot;SELECT 'test' AS foo, bar FROM some_table&quot;
  $db-&gt;select('some_table', [\['? AS foo', 'test'], 'bar']);
</pre>
<p>Including a new last argument to pass many new options.</p>

<pre>  # &quot;SELECT * FROM some_table WHERE foo = 'bar' ORDER BY id DESC&quot;
  $db-&gt;select('some_table', '*', {foo =&gt; 'bar'}, {order_by =&gt; {-desc =&gt; 'id'}});
  # &quot;SELECT * FROM some_table LIMIT 10 OFFSET 20&quot;
  $db-&gt;select('some_table', '*', undef, {limit =&gt; 10, offset =&gt; 20});
  # &quot;SELECT * FROM some_table WHERE foo = 23 GROUP BY foo, bar&quot;
  $db-&gt;select('some_table', '*', {foo =&gt; 23}, {group_by =&gt; ['foo', 'bar']});
  # &quot;SELECT * FROM t WHERE a = 'b' GROUP BY c HAVING d = 'e'&quot;
  $db-&gt;select('t', '*', {a =&gt; 'b'}, {group_by =&gt; ['c'], having =&gt; {d =&gt; 'e'}});
  # &quot;SELECT * FROM some_table WHERE id = 1 FOR UPDATE&quot;
  $db-&gt;select('some_table', '*', {id =&gt; 1}, {for =&gt; 'update'});
  # &quot;SELECT * FROM some_table WHERE id = 1 FOR UPDATE SKIP LOCKED&quot;
  $db-&gt;select('some_table', '*', {id =&gt; 1}, {for =&gt; \'update skip locked'});
</pre> <h3>select_p</h3>
<pre>  my $promise = $db-&gt;select_p($source, $fields, $where, \%options);
</pre>
<p>Same as &quot;select&quot;, but performs all operations non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $db-&gt;select_p(some_table =&gt; ['foo'] =&gt; {bar =&gt; 'yada'})-&gt;then(sub ($results) {
    ...
  })-&gt;catch(sub ($err) {
    ...
  })-&gt;wait;
</pre> <h3>tables</h3>
<pre>  my $tables = $db-&gt;tables;
</pre>
<p>Return table and view names for this database, that are visible to the current user and not internal, as an array reference.</p>

<pre>  # Names of all tables
  say for @{$db-&gt;tables};
</pre> <h3>unlisten</h3>
<pre>  $db = $db-&gt;unlisten('foo');
  $db = $db-&gt;unlisten('*');
</pre>
<p>Unsubscribe from a channel, &quot;*&quot; can be used to unsubscribe from all channels.</p> <h3>update</h3>
<pre>  my $results = $db-&gt;update($table, \%fieldvals, \%where, \%options);
</pre>
<p>Generate an &quot;UPDATE&quot; statement with &quot;abstract&quot; in Mojo::Pg (usually an SQL::Abstract::Pg object) and execute it with &quot;query&quot;. You can also append a callback to perform operations non-blocking.</p>

<pre>  $db-&gt;update(some_table =&gt; {foo =&gt; 'baz'} =&gt; {foo =&gt; 'bar'} =&gt; sub ($db, $err, $results) {
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>Use all the same argument variations you would pass to the &quot;update&quot; method of SQL::Abstract.</p>

<pre>  # &quot;UPDATE some_table SET foo = 'bar' WHERE id = 23&quot;
  $db-&gt;update('some_table', {foo =&gt; 'bar'}, {id =&gt; 23});
  # &quot;UPDATE some_table SET foo = {1,2,3} WHERE id = 23&quot;
  $db-&gt;update('some_table', {foo =&gt; [1, 2, 3]}, {id =&gt; 23});
  # &quot;UPDATE some_table SET foo = 'bar' WHERE foo LIKE '%test%'&quot;
  $db-&gt;update('some_table', {foo =&gt; 'bar'}, {foo =&gt; {-like =&gt; '%test%'}});
  # &quot;UPDATE some_table SET foo = 'bar' WHERE id = 23 RETURNING id&quot;
  $db-&gt;update('some_table', {foo =&gt; 'bar'}, {id =&gt; 23}, {returning =&gt; 'id'});
  # &quot;UPDATE some_table SET foo = '[1,2,3]' WHERE bar = 23&quot;
  $db-&gt;update('some_table', {foo =&gt; {-json =&gt; [1, 2, 3]}}, {bar =&gt; 23});
</pre> <h3>update_p</h3>
<pre>  my $promise = $db-&gt;update_p($table, \%fieldvals, \%where, \%options);
</pre>
<p>Same as &quot;update&quot;, but performs all operations non-blocking and returns a Mojo::Promise object instead of accepting a callback.</p>

<pre>  $db-&gt;update_p(some_table =&gt; {foo =&gt; 'baz'} =&gt; {foo =&gt; 'bar'})-&gt;then(sub ($results) {
    ...
  })-&gt;catch(sub ($err) {
    ...
  })-&gt;wait;
</pre> <h2>SEE ALSO</h2>
<p>Mojo::Pg, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
