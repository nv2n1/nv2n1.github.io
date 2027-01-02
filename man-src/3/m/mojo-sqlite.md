---
title: "Mojo::SQLite(3)"
name: "mojo-sqlite"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-sqlite/"
description: "Mojo::SQLite – A tiny Mojolicious wrapper for SQLite"
---

<p>Mojo::SQLite – A tiny Mojolicious wrapper for SQLite</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::SQLite;
  # Select the library version
  my $sql = Mojo::SQLite-&gt;new('sqlite:test.db');
  say $sql-&gt;db-&gt;query('select sqlite_version() as version')-&gt;hash-&gt;{version};
  # Use migrations to create a table
  $sql-&gt;migrations-&gt;name('my_names_app')-&gt;from_string(&lt;&lt;EOF)-&gt;migrate;
  -- 1 up
  create table names (id integer primary key autoincrement, name text);
  -- 1 down
  drop table names;
  EOF
  # Use migrations to drop and recreate the table
  $sql-&gt;migrations-&gt;migrate(0)-&gt;migrate;
  # Get a database handle from the cache for multiple queries
  my $db = $sql-&gt;db;
  # Use SQL::Abstract to generate simple CRUD queries for you
  $db-&gt;insert('names', {name =&gt; 'Isabel'});
  my $id = $db-&gt;select('names', ['id'], {name =&gt; 'Isabel'})-&gt;hash-&gt;{id};
  $db-&gt;update('names', {name =&gt; 'Bel'}, {id =&gt; $id});
  $db-&gt;delete('names', {name =&gt; 'Bel'});
  # Insert a few rows in a transaction with SQL and placeholders
  eval {
    my $tx = $db-&gt;begin;
    $db-&gt;query('insert into names (name) values (?)', 'Sara');
    $db-&gt;query('insert into names (name) values (?)', 'Stefan');
    $tx-&gt;commit;
  };
  say $@ if $@;
  # Insert another row with SQL::Abstract and return the generated id
  say $db-&gt;insert('names', {name =&gt; 'Daniel'})-&gt;last_insert_id;
  
  # JSON roundtrip
  say $db-&gt;query('select ? as foo', {json =&gt; {bar =&gt; 'baz'}})
    -&gt;expand(json =&gt; 'foo')-&gt;hash-&gt;{foo}{bar};
  # Select one row at a time
  my $results = $db-&gt;query('select * from names');
  while (my $next = $results-&gt;hash) {
    say $next-&gt;{name};
  }
  # Select all rows with SQL::Abstract
  say $_-&gt;{name} for $db-&gt;select('names')-&gt;hashes-&gt;each;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::SQLite is a tiny wrapper around DBD::SQLite that makes SQLite &lt;https://www.sqlite.org/&gt; a lot of fun to use with the Mojolicious &lt;https://mojolico.us&gt; real-time web framework. Use all SQL features &lt;http://sqlite.org/lang.html&gt; SQLite has to offer, generate CRUD queries from data structures, and manage your database schema with migrations.</p> <h2>BASICS</h2>
<p>Database and statement handles are cached automatically, so they can be reused transparently to increase performance. And you can handle connection timeouts gracefully by holding on to them only for short amounts of time.</p>

<pre>  use Mojolicious::Lite;
  use Mojo::SQLite;
  helper sqlite =&gt; sub { state $sql = Mojo::SQLite-&gt;new('sqlite:test.db') };
  get '/' =&gt; sub ($c) {
    my $db = $c-&gt;sqlite-&gt;db;
    $c-&gt;render(json =&gt; $db-&gt;query(q{select datetime('now','localtime') as now})-&gt;hash);
  };
  app-&gt;start;
</pre>
<p>In this example application, we create a &quot;sqlite&quot; helper to store a Mojo::SQLite object. Our action calls that helper and uses the method &quot;db&quot; in Mojo::SQLite to dequeue a Mojo::SQLite::Database object from the connection pool. Then we use the method &quot;query&quot; in Mojo::SQLite::Database to execute an SQL &lt;http://www.postgresql.org/docs/current/static/sql.html&gt; statement, which returns a Mojo::SQLite::Results object. And finally we call the method &quot;hash&quot; in Mojo::SQLite::Results to retrieve the first row as a hash reference.</p>
<p>All I/O and queries are performed synchronously, and SQLite's default journal mode only supports concurrent reads from multiple processes while the database is not being written. The &quot;Write-Ahead Log&quot; journal mode allows multiple processes to read and write concurrently to the same database file (but only one can write at a time). WAL mode is enabled by the &quot;wal_mode&quot; option, currently enabled by default, and persists when opening that same database in the future.</p>

<pre>  # Performed concurrently (concurrent with writing only with WAL journaling mode)
  my $pid = fork || die $!;
  say $sql-&gt;db-&gt;query(q{select datetime('now','localtime') as time})-&gt;hash-&gt;{time};
  exit unless $pid;
</pre>
<p>The &quot;no_wal&quot; option prevents WAL mode from being enabled in new databases but doesn't affect databases where it has already been enabled. &quot;wal_mode&quot; may not be set by default in a future release. See &lt;http://sqlite.org/wal.html&gt; and &quot;journal_mode&quot; in DBD::SQLite for more information.</p>
<p>The double-quoted string literal misfeature <br/> &lt;https://sqlite.org/quirks.html#double_quoted_string_literals_are_accepted&gt; is disabled for all connections since Mojo::SQLite 3.003; use single quotes for string literals and double quotes for identifiers, as is normally recommended.</p>
<p>All cached database handles will be reset automatically if a new process has been forked, this allows multiple processes to share the same Mojo::SQLite object safely.</p>
<p>Any database errors will throw an exception as &quot;RaiseError&quot; is automatically enabled, so use &quot;eval&quot; or Try::Tiny to catch them. This makes transactions with &quot;begin&quot; in Mojo::SQLite::Database easy.</p>
<p>While passing a file path of &quot;:memory:&quot; (or a custom &quot;dsn&quot; with &quot;mode=memory&quot;) will create a temporary database, in-memory databases cannot be shared between connections, so subsequent calls to &quot;db&quot; may return connections to completely different databases. For a temporary database that can be shared between connections and processes, pass a file path of &quot;:temp:&quot; to store the database in a temporary directory (this is the default), or consider constructing a temporary directory yourself with File::Temp if you need to reuse the filename. A temporary directory allows SQLite to create additional temporary files &lt;https://www.sqlite.org/tempfiles.html&gt; safely.</p>

<pre>  use File::Spec::Functions 'catfile';
  use File::Temp;
  use Mojo::SQLite;
  my $tempdir = File::Temp-&gt;newdir; # Deleted when object goes out of scope
  my $tempfile = catfile $tempdir, 'test.db';
  my $sql = Mojo::SQLite-&gt;new-&gt;from_filename($tempfile);
</pre> <h2>EXAMPLES</h2>
<p>This distribution also contains a well-structured example blog application &lt;https://github.com/Grinnz/Mojo-SQLite/tree/master/examples/blog&gt; you can use for inspiration. This application shows how to apply the MVC design pattern in practice.</p> <h2>EVENTS</h2>
<p>Mojo::SQLite inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>connection</h3>
<pre>  $sql-&gt;on(connection =&gt; sub ($sql, $dbh) {
    $dbh-&gt;do('pragma journal_size_limit=1000000');
  });
</pre>
<p>Emitted when a new database connection has been established.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::SQLite implements the following attributes.</p> <h3>abstract</h3>
<pre>  my $abstract = $sql-&gt;abstract;
  $sql         = $sql-&gt;abstract(SQL::Abstract-&gt;new);
</pre>
<p>SQL::Abstract object used to generate CRUD queries for Mojo::SQLite::Database, defaults to a SQL::Abstract::Pg object with &quot;name_sep&quot; set to &quot;.&quot; and &quot;quote_char&quot; set to &quot;&quot;&quot;.</p>

<pre>  # Generate WHERE clause and bind values
  my($stmt, @bind) = $sql-&gt;abstract-&gt;where({foo =&gt; 'bar', baz =&gt; 'yada'});
</pre>
<p>SQL::Abstract::Pg provides additional features to the SQL::Abstract query methods in Mojo::SQLite::Database such as &quot;-json&quot; and &quot;limit&quot;/&quot;offset&quot;. The &quot;for&quot; feature is not applicable to SQLite queries.</p>

<pre>  $sql-&gt;db-&gt;select(['some_table', ['other_table', foo_id =&gt; 'id']],
    ['foo', [bar =&gt; 'baz'], \q{datetime('now') as dt}],
    {foo =&gt; 'value'},
    {order_by =&gt; 'foo', limit =&gt; 10, offset =&gt; 5, group_by =&gt; ['foo'], having =&gt; {baz =&gt; 'value'}});
  # Upsert supported since SQLite 3.24.0
  $sql-&gt;db-&gt;insert('some_table', {name =&gt; $name, value =&gt; $value},
    {on_conflict =&gt; [name =&gt; {value =&gt; \'&quot;excluded&quot;.&quot;value&quot;'}]});
</pre> <h3>auto_migrate</h3>
<pre>  my $bool = $sql-&gt;auto_migrate;
  $sql     = $sql-&gt;auto_migrate($bool);
</pre>
<p>Automatically migrate to the latest database schema with &quot;migrations&quot;, as soon as &quot;db&quot; has been called for the first time.</p> <h3>database_class</h3>
<pre>  my $class = $sql-&gt;database_class;
  $sql      = $sql-&gt;database_class('MyApp::Database');
</pre>
<p>Class to be used by &quot;db&quot;, defaults to Mojo::SQLite::Database. Note that this class needs to have already been loaded before &quot;db&quot; is called.</p> <h3>dsn</h3>
<pre>  my $dsn = $sql-&gt;dsn;
  $sql    = $sql-&gt;dsn('dbi:SQLite:uri=file:foo.db');
</pre>
<p>Data source name, defaults to &quot;dbi:SQLite:dbname=&quot; followed by a path to a temporary file.</p> <h3>max_connections</h3>
<pre>  my $max = $sql-&gt;max_connections;
  $sql    = $sql-&gt;max_connections(3);
</pre>
<p>Maximum number of idle database handles to cache for future use, defaults to 1.</p> <h3>migrations</h3>
<pre>  my $migrations = $sql-&gt;migrations;
  $sql           = $sql-&gt;migrations(Mojo::SQLite::Migrations-&gt;new);
</pre>
<p>Mojo::SQLite::Migrations object you can use to change your database schema more easily.</p>

<pre>  # Load migrations from file and migrate to latest version
  $sql-&gt;migrations-&gt;from_file('/home/dbook/migrations.sql')-&gt;migrate;
</pre> <h3>options</h3>
<pre>  my $options = $sql-&gt;options;
  $sql        = $sql-&gt;options({AutoCommit =&gt; 1, RaiseError =&gt; 1});
</pre>
<p>Options for database handles, defaults to setting &quot;sqlite_string_mode&quot; to &quot;DBD_SQLITE_STRING_MODE_UNICODE_FALLBACK&quot;, setting &quot;AutoCommit&quot;, &quot;AutoInactiveDestroy&quot; and &quot;RaiseError&quot;, and deactivating &quot;PrintError&quot;. Note that &quot;AutoCommit&quot; and &quot;RaiseError&quot; are considered mandatory, so deactivating them would be very dangerous. See &quot;ATTRIBUTES COMMON TO ALL HANDLES&quot; in DBI and &quot;DRIVER PRIVATE ATTRIBUTES&quot; in DBD::SQLite for more information on available options.</p> <h3>parent</h3>
<pre>  my $parent = $sql-&gt;parent;
  $sql       = $sql-&gt;parent(Mojo::SQLite-&gt;new);
</pre>
<p>Another Mojo::SQLite object to use for connection management, instead of establishing and caching our own database connections.</p> <h2>METHODS</h2>
<p>Mojo::SQLite inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>new</h3>
<pre>  my $sql = Mojo::SQLite-&gt;new;
  my $sql = Mojo::SQLite-&gt;new('file:test.db);
  my $sql = Mojo::SQLite-&gt;new('sqlite:test.db');
  my $sql = Mojo::SQLite-&gt;new(Mojo::SQLite-&gt;new);
</pre>
<p>Construct a new Mojo::SQLite object and parse connection string with &quot;from_string&quot; if necessary.</p>

<pre>  # Customize configuration further
  my $sql = Mojo::SQLite-&gt;new-&gt;dsn('dbi:SQLite:dbname=test.db');
  my $sql = Mojo::SQLite-&gt;new-&gt;dsn('dbi:SQLite:uri=file:test.db?mode=memory');
  # Pass filename directly
  my $sql = Mojo::SQLite-&gt;new-&gt;from_filename($filename);
</pre> <h3>db</h3>
<pre>  my $db = $sql-&gt;db;
</pre>
<p>Get a database object based on &quot;database_class&quot; (which is usually Mojo::SQLite::Database) for a cached or newly established database connection. The DBD::SQLite database handle will be automatically cached again when that object is destroyed, so you can handle problems like connection timeouts gracefully by holding on to it only for short amounts of time.</p>

<pre>  # Add up all the money
  say $sql-&gt;db-&gt;select('accounts')
    -&gt;hashes-&gt;reduce(sub { $a-&gt;{money} + $b-&gt;{money} });
</pre> <h3>from_filename</h3>
<pre>  $sql = $sql-&gt;from_filename('C:\\Documents and Settings\\foo &amp; bar.db', $options);
</pre>
<p>Parse database filename directly. Unlike &quot;from_string&quot;, the filename is parsed as a local filename and not a URL. A hashref of &quot;options&quot; may be passed as the second argument.</p>

<pre>  # Absolute filename
  $sql-&gt;from_filename('/home/fred/data.db');
  # Relative to current directory
  $sql-&gt;from_filename('data.db');
  # Temporary file database (default)
  $sql-&gt;from_filename(':temp:');
  # In-memory temporary database (single connection only)
  my $db = $sql-&gt;from_filename(':memory:')-&gt;db;
  # Additional options
  $sql-&gt;from_filename($filename, { PrintError =&gt; 1 });
  
  # Readonly connection without WAL mode
  $sql-&gt;from_filename($filename, { ReadOnly =&gt; 1, no_wal =&gt; 1 });
  
  # Strict unicode strings and WAL mode
  use DBD::SQLite::Constants ':dbd_sqlite_string_mode';
  $sql-&gt;from_filename($filename, { sqlite_string_mode =&gt; DBD_SQLITE_STRING_MODE_UNICODE_STRICT, wal_mode =&gt; 1 });
</pre> <h3>from_string</h3>
<pre>  $sql = $sql-&gt;from_string('test.db');
  $sql = $sql-&gt;from_string('file:test.db');
  $sql = $sql-&gt;from_string('file:///C:/foo/bar.db');
  $sql = $sql-&gt;from_string('sqlite:C:%5Cfoo%5Cbar.db');
  $sql = $sql-&gt;from_string(Mojo::SQLite-&gt;new);
</pre>
<p>Parse configuration from connection string or use another Mojo::SQLite object as &quot;parent&quot;. Connection strings are parsed as URLs, so you should construct them using a module like Mojo::URL, URI::file, or URI::db. For portability on non-Unix-like systems, either construct the URL with the &quot;sqlite&quot; scheme, or use &quot;new&quot; in URI::file to construct a URL with the &quot;file&quot; scheme. A URL with no scheme will be parsed as a &quot;file&quot; URL, and &quot;file&quot; URLs are parsed according to the current operating system. If specified, the hostname must be &quot;localhost&quot;. If the URL has a query string, it will be parsed and applied to &quot;options&quot;.</p>

<pre>  # Absolute filename
  $sql-&gt;from_string('sqlite:////home/fred/data.db');
  $sql-&gt;from_string('sqlite://localhost//home/fred/data.db');
  $sql-&gt;from_string('sqlite:/home/fred/data.db');
  $sql-&gt;from_string('file:///home/fred/data.db');
  $sql-&gt;from_string('file://localhost/home/fred/data.db');
  $sql-&gt;from_string('file:/home/fred/data.db');
  $sql-&gt;from_string('///home/fred/data.db');
  $sql-&gt;from_string('//localhost/home/fred/data.db');
  $sql-&gt;from_string('/home/fred/data.db');
  # Relative to current directory
  $sql-&gt;from_string('sqlite:data.db');
  $sql-&gt;from_string('file:data.db');
  $sql-&gt;from_string('data.db');
  # Connection string must be a valid URL
  $sql-&gt;from_string(Mojo::URL-&gt;new-&gt;scheme('sqlite')-&gt;path($filename));
  $sql-&gt;from_string(URI::db-&gt;new-&gt;Mojo::Base::tap(engine =&gt; 'sqlite')-&gt;Mojo::Base::tap(dbname =&gt; $filename));
  $sql-&gt;from_string(URI::file-&gt;new($filename));
  # Temporary file database (default)
  $sql-&gt;from_string(':temp:');
  # In-memory temporary database (single connection only)
  my $db = $sql-&gt;from_string(':memory:')-&gt;db;
  # Additional options
  $sql-&gt;from_string('data.db?PrintError=1&amp;sqlite_allow_multiple_statements=1');
  $sql-&gt;from_string(Mojo::URL-&gt;new-&gt;scheme('sqlite')-&gt;path($filename)-&gt;query(sqlite_see_if_its_a_number =&gt; 1));
  $sql-&gt;from_string(URI::file-&gt;new($filename)-&gt;Mojo::Base::tap(query_form =&gt; {PrintError =&gt; 1}));
  # Readonly connection without WAL mode
  $sql-&gt;from_string('data.db?ReadOnly=1&amp;no_wal=1');
  # String unicode strings and WAL mode
  use DBD::SQLite::Constants ':dbd_sqlite_string_mode';
  $sql-&gt;from_string(Mojo::URL-&gt;new-&gt;scheme('sqlite')-&gt;path('data.db')
    -&gt;query(sqlite_string_mode =&gt; DBD_SQLITE_STRING_MODE_UNICODE_STRICT, wal_mode =&gt; 1));
</pre> <h2>DEBUGGING</h2>
<p>You can set the &quot;DBI_TRACE&quot; environment variable to get some advanced diagnostics information printed by DBI.</p>

<pre>  DBI_TRACE=1
  DBI_TRACE=15
  DBI_TRACE=SQL
</pre> <h2>REFERENCE</h2>
<p>This is the class hierarchy of the Mojo::SQLite distribution.</p>
<ul> <li>Mojo::SQLite</li> <li>Mojo::SQLite::Database</li> <li>Mojo::SQLite::Migrations</li> <li>Mojo::SQLite::Results</li> <li>Mojo::SQLite::Transaction</li>
</ul> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>CREDITS</h2>
<p>Sebastian Riedel, author of Mojo::Pg, which this distribution is based on.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojo::Pg, DBD::SQLite</p>
