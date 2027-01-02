---
title: "Mojo::Pg(3)"
name: "mojo-pg"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-pg/"
description: "Mojo::Pg – Mojolicious ♥ PostgreSQL"
---

<p>Mojo::Pg – Mojolicious ♥ PostgreSQL</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Pg;
  # Use a PostgreSQL connection string for configuration
  my $pg = Mojo::Pg-&gt;new('postgresql://postgres@/test');
  # Select the server version
  say $pg-&gt;db-&gt;query('SELECT VERSION() AS version')-&gt;hash-&gt;{version};
  # Use migrations to create a table
  $pg-&gt;migrations-&gt;name('my_names_app')-&gt;from_string(&lt;&lt;EOF)-&gt;migrate;
  -- 1 up
  CREATE TABLE names (id SERIAL PRIMARY KEY, name TEXT);
  -- 1 down
  DROP TABLE names;
  EOF
  # Use migrations to drop and recreate the table
  $pg-&gt;migrations-&gt;migrate(0)-&gt;migrate;
  # Get a database handle from the cache for multiple queries
  my $db = $pg-&gt;db;
  # Use SQL::Abstract to generate simple CRUD queries for you
  $db-&gt;insert('names', {name =&gt; 'Isabell'});
  my $id = $db-&gt;select('names', ['id'], {name =&gt; 'Isabell'})-&gt;hash-&gt;{id};
  $db-&gt;update('names', {name =&gt; 'Belle'}, {id =&gt; $id});
  $db-&gt;delete('names', {name =&gt; 'Belle'});
  # Insert a few rows in a transaction with SQL and placeholders
  eval {
    my $tx = $db-&gt;begin;
    $db-&gt;query('INSERT INTO names (name) VALUES (?)', 'Sara');
    $db-&gt;query('INSERT INTO names (name) VALUES (?)', 'Stefan');
    $tx-&gt;commit;
  };
  say $@ if $@;
  # Insert another row with SQL::Abstract and return the generated id
  say $db-&gt;insert('names', {name =&gt; 'Daniel'}, {returning =&gt; 'id'})-&gt;hash-&gt;{id};
  # JSON roundtrip
  say $db-&gt;query('SELECT ?::JSON AS foo', {json =&gt; {bar =&gt; 'baz'}})
    -&gt;expand-&gt;hash-&gt;{foo}{bar};
  # Select all rows blocking with SQL::Abstract
  say $_-&gt;{name} for $db-&gt;select('names')-&gt;hashes-&gt;each;
  # Select all rows non-blocking with SQL::Abstract
  $db-&gt;select('names' =&gt; sub ($db, $err, $results) {
    die $err if $err;
    say $_-&gt;{name} for $results-&gt;hashes-&gt;each;
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
  # Concurrent non-blocking queries (synchronized with promises)
  my $now   = $pg-&gt;db-&gt;query_p('SELECT NOW() AS now');
  my $names = $pg-&gt;db-&gt;query_p('SELECT * FROM names');
  Mojo::Promise-&gt;all($now, $names)-&gt;then(sub ($now, $names) {
    say $now-&gt;[0]-&gt;hash-&gt;{now};
    say $_-&gt;{name} for $names-&gt;[0]-&gt;hashes-&gt;each;
  })-&gt;catch(sub ($err) {
    warn "Something went wrong: $err";
  })-&gt;wait;
  # Send and receive notifications non-blocking
  $pg-&gt;pubsub-&gt;listen(foo =&gt; sub ($pubsub, $payload) {
    say "foo: $payload";
    $pubsub-&gt;notify(bar =&gt; $payload);
  });
  $pg-&gt;pubsub-&gt;listen(bar =&gt; sub ($pubsub, $payload) {
    say "bar: $payload";
  });
  $pg-&gt;pubsub-&gt;notify(foo =&gt; 'PostgreSQL rocks!');
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Pg is a tiny wrapper around DBD::Pg that makes PostgreSQL &lt;http://www.postgresql.org&gt; a lot of fun to use with the Mojolicious &lt;https://mojolicious.org&gt; real-time web framework. Perform queries blocking and non-blocking, use all SQL features &lt;https://www.postgresql.org/docs/current/static/sql.html&gt; PostgreSQL has to offer, generate CRUD queries from data structures, manage your database schema with migrations and build scalable real-time web applications with the publish/subscribe pattern.</p> <h2>BASICS</h2>
<p>Database and statement handles are cached automatically, and will be reused transparently to increase performance. You can handle connection timeouts gracefully by holding on to them only for short amounts of time.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Mojo::Pg;
  helper pg =&gt; sub { state $pg = Mojo::Pg-&gt;new('postgresql://postgres@/test') };
  get '/' =&gt; sub ($c) {
    my $db = $c-&gt;pg-&gt;db;
    $c-&gt;render(json =&gt; $db-&gt;query('SELECT NOW() AS now')-&gt;hash);
  };
  app-&gt;start;
</pre>
<p>In this example application, we create a &quot;pg&quot; helper to store a Mojo::Pg object. Our action calls that helper and uses the method &quot;db&quot; in Mojo::Pg to dequeue a Mojo::Pg::Database object from the connection pool. Then we use the method &quot;query&quot; in Mojo::Pg::Database to execute an SQL &lt;http://www.postgresql.org/docs/current/static/sql.html&gt; statement, which returns a Mojo::Pg::Results object. And finally we call the method &quot;hash&quot; in Mojo::Pg::Results to retrieve the first row as a hash reference.</p>
<p>While all I/O operations are performed blocking, you can wait for long running queries asynchronously, allowing the Mojo::IOLoop event loop to perform other tasks in the meantime. Since database connections usually have a very low latency, this often results in very good performance.</p>
<p>Every database connection can only handle one active query at a time, this includes asynchronous ones. To perform multiple queries concurrently, you have to use multiple connections.</p>

<pre>  # Performed concurrently (5 seconds)
  $pg-&gt;db-&gt;query('SELECT PG_SLEEP(5)' =&gt; sub ($db, $err, $results) {...});
  $pg-&gt;db-&gt;query('SELECT PG_SLEEP(5)' =&gt; sub ($db, $err, $results) {...});
</pre>
<p>All cached database handles will be reset automatically if a new process has been forked, this allows multiple processes to share the same Mojo::Pg object safely.</p> <h2>GROWING</h2>
<p>And as your application grows, you can move queries into model classes.</p>

<pre>  package MyApp::Model::Time;
  use Mojo::Base -base, -signatures;
  has 'pg';
  sub now ($self) {
    return $self-&gt;pg-&gt;db-&gt;query('SELECT NOW() AS now')-&gt;hash;
  }
  1;
</pre>
<p>Which get integrated into your application with helpers.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Mojo::Pg;
  use MyApp::Model::Time;
  helper pg   =&gt; sub { state $pg   = Mojo::Pg-&gt;new('postgresql://postgres@/test') };
  helper time =&gt; sub { state $time = MyApp::Model::Time-&gt;new(pg =&gt; shift-&gt;pg) };
  get '/' =&gt; sub ($c) {
    $c-&gt;render(json =&gt; $c-&gt;time-&gt;now);
  };
  app-&gt;start;
</pre> <h2>EXAMPLES</h2>
<p>This distribution also contains two great example applications &lt;https://github.com/mojolicious/mojo-pg/tree/main/examples/&gt; you can use for inspiration. The minimal chat &lt;https://github.com/mojolicious/mojo-pg/tree/main/examples/chat.pl&gt; application will show you how to scale WebSockets to multiple servers, and the well-structured blog &lt;https://github.com/mojolicious/mojo-pg/tree/main/examples/blog&gt; application how to apply the MVC design pattern in practice.</p> <h2>EVENTS</h2>
<p>Mojo::Pg inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>connection</h3>
<pre>  $pg-&gt;on(connection =&gt; sub ($pg, $dbh) {
    ...
  });
</pre>
<p>Emitted when a new database connection has been established.</p>

<pre>  $pg-&gt;on(connection =&gt; sub ($pg, $dbh) {
    $dbh-&gt;do('SET search_path TO my_schema');
  });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::Pg implements the following attributes.</p> <h3>abstract</h3>
<pre>  my $abstract = $pg-&gt;abstract;
  $pg          = $pg-&gt;abstract(SQL::Abstract::Pg-&gt;new);
</pre>
<p>SQL::Abstract::Pg object used to generate CRUD queries for Mojo::Pg::Database, defaults to enabling &quot;array_datatypes&quot; and setting &quot;name_sep&quot; to &quot;.&quot; and &quot;quote_char&quot; to &quot;&quot;&quot;.</p>

<pre>  # Generate WHERE clause and bind values
  my($stmt, @bind) = $pg-&gt;abstract-&gt;where({foo =&gt; 'bar', baz =&gt; 'yada'});
</pre> <h3>auto_migrate</h3>
<pre>  my $bool = $pg-&gt;auto_migrate;
  $pg      = $pg-&gt;auto_migrate($bool);
</pre>
<p>Automatically migrate to the latest database schema with &quot;migrations&quot;, as soon as &quot;db&quot; has been called for the first time.</p> <h3>database_class</h3>
<pre>  my $class = $pg-&gt;database_class;
  $pg       = $pg-&gt;database_class('MyApp::Database');
</pre>
<p>Class to be used by &quot;db&quot;, defaults to Mojo::Pg::Database. Note that this class needs to have already been loaded before &quot;db&quot; is called.</p> <h3>dsn</h3>
<pre>  my $dsn = $pg-&gt;dsn;
  $pg     = $pg-&gt;dsn('dbi:Pg:dbname=foo');
</pre>
<p>Data source name, defaults to &quot;dbi:Pg:&quot;.</p> <h3>max_connections</h3>
<pre>  my $max = $pg-&gt;max_connections;
  $pg     = $pg-&gt;max_connections(3);
</pre>
<p>Maximum number of idle database handles to cache for future use, defaults to 1.</p> <h3>migrations</h3>
<pre>  my $migrations = $pg-&gt;migrations;
  $pg            = $pg-&gt;migrations(Mojo::Pg::Migrations-&gt;new);
</pre>
<p>Mojo::Pg::Migrations object you can use to change your database schema more easily.</p>

<pre>  # Load migrations from file and migrate to latest version
  $pg-&gt;migrations-&gt;from_file('/home/sri/migrations.sql')-&gt;migrate;
</pre> <h3>options</h3>
<pre>  my $options = $pg-&gt;options;
  $pg         = $pg-&gt;options({AutoCommit =&gt; 1, RaiseError =&gt; 1});
</pre>
<p>Options for database handles, defaults to activating &quot;AutoCommit&quot;, &quot;AutoInactiveDestroy&quot; as well as &quot;RaiseError&quot; and deactivating &quot;PrintError&quot; as well as &quot;PrintWarn&quot;. Note that &quot;AutoCommit&quot; and &quot;RaiseError&quot; are considered mandatory, so deactivating them would be very dangerous.</p> <h3>parent</h3>
<pre>  my $parent = $pg-&gt;parent;
  $pg        = $pg-&gt;parent(Mojo::Pg-&gt;new);
</pre>
<p>Another Mojo::Pg object to use for connection management, instead of establishing and caching our own database connections.</p> <h3>password</h3>
<pre>  my $password = $pg-&gt;password;
  $pg          = $pg-&gt;password('s3cret');
</pre>
<p>Database password, defaults to an empty string.</p> <h3>pubsub</h3>
<pre>  my $pubsub = $pg-&gt;pubsub;
  $pg        = $pg-&gt;pubsub(Mojo::Pg::PubSub-&gt;new);
</pre>
<p>Mojo::Pg::PubSub object you can use to send and receive notifications very efficiently, by sharing a single database connection with many consumers.</p>

<pre>  # Subscribe to a channel
  $pg-&gt;pubsub-&gt;listen(news =&gt; sub ($pubsub, $payload) {
    say &quot;Received: $payload&quot;;
  });
  # Notify a channel
  $pg-&gt;pubsub-&gt;notify(news =&gt; 'PostgreSQL rocks!');
</pre> <h3>search_path</h3>
<pre>  my $path = $pg-&gt;search_path;
  $pg      = $pg-&gt;search_path(['$user', 'foo', 'public']);
</pre>
<p>Schema search path assigned to all new connections.</p>

<pre>  # Isolate tests and avoid race conditions when running them in parallel
  my $pg = Mojo::Pg-&gt;new('postgresql:///test')-&gt;search_path(['test_one']);
  $pg-&gt;db-&gt;query('DROP SCHEMA IF EXISTS test_one CASCADE');
  $pg-&gt;db-&gt;query('CREATE SCHEMA test_one');
  ...
  $pg-&gt;db-&gt;query('DROP SCHEMA test_one CASCADE');
</pre> <h3>username</h3>
<pre>  my $username = $pg-&gt;username;
  $pg          = $pg-&gt;username('sri');
</pre>
<p>Database username, defaults to an empty string.</p> <h2>METHODS</h2>
<p>Mojo::Pg inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>db</h3>
<pre>  my $db = $pg-&gt;db;
</pre>
<p>Get a database object based on &quot;database_class&quot; (which is usually Mojo::Pg::Database) for a cached or newly established database connection. The DBD::Pg database handle will be automatically cached again when that object is destroyed, so you can handle problems like connection timeouts gracefully by holding on to it only for short amounts of time.</p>

<pre>  # Add up all the money
  say $pg-&gt;db-&gt;select('accounts')-&gt;hashes-&gt;reduce(sub { $a-&gt;{money} + $b-&gt;{money} });
</pre> <h3>from_string</h3>
<pre>  $pg = $pg-&gt;from_string('postgresql://postgres@/test');
  $pg = $pg-&gt;from_string(Mojo::Pg-&gt;new);
</pre>
<p>Parse configuration from connection string or use another Mojo::Pg object as &quot;parent&quot;.</p>

<pre>  # Just a database
  $pg-&gt;from_string('postgresql:///db1');
  # Just a service
  $pg-&gt;from_string('postgresql://?service=foo');
  # Username and database
  $pg-&gt;from_string('postgresql://sri@/db2');
  # Short scheme, username, password, host and database
  $pg-&gt;from_string('postgres://sri:s3cret@localhost/db3');
  # Username, domain socket and database
  $pg-&gt;from_string('postgresql://sri@%2ftmp%2fpg.sock/db4');
  # Username, database and additional options
  $pg-&gt;from_string('postgresql://sri@/db5?PrintError=1&amp;pg_server_prepare=0');
  # Service and additional options
  $pg-&gt;from_string('postgresql://?service=foo&amp;PrintError=1&amp;RaiseError=0');
  # Username, database, an option and search_path
  $pg-&gt;from_string('postgres://sri@/db6?&amp;PrintError=1&amp;search_path=test_schema');
</pre> <h3>new</h3>
<pre>  my $pg = Mojo::Pg-&gt;new;
  my $pg = Mojo::Pg-&gt;new('postgresql://postgres@/test');
  my $pg = Mojo::Pg-&gt;new(Mojo::Pg-&gt;new);
</pre>
<p>Construct a new Mojo::Pg object and parse connection string with &quot;from_string&quot; if necessary.</p>

<pre>  # Customize configuration further
  my $pg = Mojo::Pg-&gt;new-&gt;dsn('dbi:Pg:service=foo');
</pre> <h3>reset</h3>
<pre>  $pg = $pg-&gt;reset;
</pre>
<p>Reset connection cache.</p> <h2>DEBUGGING</h2>
<p>You can set the &quot;DBI_TRACE&quot; environment variable to get some advanced diagnostics information printed by DBI.</p>

<pre>  DBI_TRACE=1
  DBI_TRACE=15
  DBI_TRACE=SQL
</pre> <h2>API</h2>
<p>This is the class hierarchy of the Mojo::Pg distribution.</p>
<ul> <li>Mojo::Pg</li> <li>Mojo::Pg::Database</li> <li>Mojo::Pg::Migrations</li> <li>Mojo::Pg::PubSub</li> <li>Mojo::Pg::Results</li> <li>Mojo::Pg::Transaction</li>
</ul> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@cpan.org&quot;.</p> <h2>CREDITS</h2>
<p>In alphabetical order:</p>

<p>Brett Watson</p><p>Christopher Eveland</p>
<p>Dan Book</p>
<p>Flavio Poletti</p>
<p>Hernan Lopes</p>
<p>Joel Berger</p>
<p>Matt S Trout</p>
<p>Peter Rabbitson</p>
<p>William Lindley</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014-2026, Sebastian Riedel and others.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>&lt;https://github.com/mojolicious/mojo-pg&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
