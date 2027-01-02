---
title: "Mojo::Pg::Migrations(3)"
name: "mojo-pg-migrations"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-pg-migrations/"
description: "Mojo::Pg::Migrations – Migrations"
---

<p>Mojo::Pg::Migrations – Migrations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Pg::Migrations;
  my $migrations = Mojo::Pg::Migrations-&gt;new(pg =&gt; $pg);
  $migrations-&gt;from_file('/home/sri/migrations.sql')-&gt;migrate;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Pg::Migrations is used by Mojo::Pg to allow database schemas to evolve easily over time. A migration file is just a collection of sql blocks, with one or more statements, separated by comments of the form &quot;-- VERSION UP/DOWN&quot;.</p>

<pre>  -- 1 up
  CREATE TABLE messages (message TEXT);
  INSERT INTO messages VALUES ('I ♥ Mojolicious!');
  -- 1 down
  DROP TABLE messages;
  -- 2 up (...you can comment freely here...)
  CREATE TABLE stuff (whatever INT);
  -- 2 down
  DROP TABLE stuff;
</pre>
<p>The idea is to let you migrate from any version, to any version, up and down. Migrations are very safe, because they are performed in transactions and only one can be performed at a time. If a single statement fails, the whole migration will fail and get rolled back. Every set of migrations has a &quot;name&quot;, which is stored together with the currently active version in an automatically created table named &quot;mojo_migrations&quot;.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Pg::Migrations implements the following attributes.</p> <h3>name</h3>
<pre>  my $name    = $migrations-&gt;name;
  $migrations = $migrations-&gt;name('foo');
</pre>
<p>Name for this set of migrations, defaults to &quot;migrations&quot;.</p> <h3>pg</h3>
<pre>  my $pg      = $migrations-&gt;pg;
  $migrations = $migrations-&gt;pg(Mojo::Pg-&gt;new);
</pre>
<p>Mojo::Pg object these migrations belong to. Note that this attribute is weakened.</p> <h2>METHODS</h2>
<p>Mojo::Pg::Migrations inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>active</h3>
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
  CREATE TABLE messages (message TEXT);
  INSERT INTO messages VALUES ('I ♥ Mojolicious!');
  -- 1 down
  DROP TABLE messages;
</pre> <h3>from_dir</h3>
<pre>  $migrations = $migrations-&gt;from_dir('/home/sri/migrations');
</pre>
<p>Extract migrations from a directory tree where each versioned migration is in a directory, named for the version, and each migration has one or both of the files named &quot;up.sql&quot; or &quot;down.sql&quot;.</p>

<pre>  migrations/1/up.sql
  migrations/1/down.sql
  migrations/2/up.sql
  migrations/3/up.sql
  migrations/3/down.sql
</pre> <h3>from_file</h3>
<pre>  $migrations = $migrations-&gt;from_file('/home/sri/migrations.sql');
</pre>
<p>Extract migrations from a file.</p> <h3>from_string</h3>
<pre>  $migrations = $migrations-&gt;from_string(
    '-- 1 up
     CREATE TABLE foo (bar INT);
     -- 1 down
     DROP TABLE foo;'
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
</pre> <h2>SEE ALSO</h2>
<p>Mojo::Pg, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
