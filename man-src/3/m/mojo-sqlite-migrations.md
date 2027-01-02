---
title: "Mojo::SQLite::Migrations(3)"
name: "mojo-sqlite-migrations"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-sqlite-migrations/"
description: "Mojo::SQLite::Migrations – Migrations"
---

<p>Mojo::SQLite::Migrations – Migrations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::SQLite::Migrations;
  my $migrations = Mojo::SQLite::Migrations-&gt;new(sqlite =&gt; $sql);
  $migrations-&gt;from_file('/home/dbook/migrations.sql')-&gt;migrate;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::SQLite::Migrations is used by Mojo::SQLite to allow database schemas to evolve easily over time. A migration file is just a collection of sql blocks, with one or more statements, separated by comments of the form &quot;-- VERSION UP/DOWN&quot;.</p>

<pre>  -- 1 up
  create table messages (message text);
  insert into messages values ('I ♥ Mojolicious!');
  -- 1 down
  drop table messages;
  -- 2 up (...you can comment freely here...)
  create table stuff (whatever integer);
  -- 2 down
  drop table stuff;
</pre>
<p>The idea is to let you migrate from any version, to any version, up and down. Migrations are very safe, because they are performed in transactions and only one can be performed at a time. If a single statement fails, the whole migration will fail and get rolled back. Every set of migrations has a &quot;name&quot;, which is stored together with the currently active version in an automatically created table named &quot;mojo_migrations&quot;.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::SQLite::Migrations implements the following attributes.</p> <h3>name</h3>
<pre>  my $name    = $migrations-&gt;name;
  $migrations = $migrations-&gt;name('foo');
</pre>
<p>Name for this set of migrations, defaults to &quot;migrations&quot;.</p> <h3>sqlite</h3>
<pre>  my $sql     = $migrations-&gt;sqlite;
  $migrations = $migrations-&gt;sqlite(Mojo::SQLite-&gt;new);
</pre>
<p>Mojo::SQLite object these migrations belong to. Note that this attribute is weakened.</p> <h2>METHODS</h2>
<p>Mojo::SQLite::Migrations inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>active</h3>
<pre>  my $version = $migrations-&gt;active;
</pre>
<p>Currently active version.</p> <h3>from_data</h3>
<pre>  $migrations = $migrations-&gt;from_data;
  $migrations = $migrations-&gt;from_data('main');
  $migrations = $migrations-&gt;from_data('main', 'file_name');
</pre>
<p>Extract migrations from a file in the DATA section of a class with &quot;data_section&quot; in Mojo::Loader, defaults to using the caller class and &quot;name&quot;.</p>

<pre>  __DATA__
  @@ migrations
  -- 1 up
  create table messages (message text);
  insert into messages values ('I ♥ Mojolicious!');
  -- 1 down
  drop table messages;
</pre> <h3>from_file</h3>
<pre>  $migrations = $migrations-&gt;from_file('/home/dbook/migrations.sql');
</pre>
<p>Extract migrations from a file.</p> <h3>from_string</h3>
<pre>  $migrations = $migrations-&gt;from_string(
    '-- 1 up
     create table foo (bar integer);
     -- 1 down
     drop table foo;'
  );
</pre>
<p>Extract migrations from string.</p> <h3>latest</h3>
<pre>  my $version = $migrations-&gt;latest;
</pre>
<p>Latest version available.</p> <h3>migrate</h3>
<pre>  $migrations = $migrations-&gt;migrate;
  $migrations = $migrations-&gt;migrate(3);
</pre>
<p>Migrate from &quot;active&quot; to a different version, up or down, defaults to using &quot;latest&quot;. All version numbers need to be positive, with version 0 representing an empty database.</p>

<pre>  # Reset database
  $migrations-&gt;migrate(0)-&gt;migrate;
</pre> <h3>sql_for</h3>
<pre>  my $sql = $migrations-&gt;sql_for(5, 10);
</pre>
<p>Get SQL to migrate from one version to another, up or down.</p> <h2>DEBUGGING</h2>
<p>You can set the &quot;MOJO_MIGRATIONS_DEBUG&quot; environment variable to get some advanced diagnostics information printed to &quot;STDERR&quot;.</p>

<pre>  MOJO_MIGRATIONS_DEBUG=1
</pre> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Mojo::SQLite</p>
