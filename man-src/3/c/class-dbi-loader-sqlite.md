---
title: "Class::DBI::Loader::SQLite(3)"
name: "class-dbi-loader-sqlite"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-loader-sqlite/"
description: "Class::DBI::Loader::SQLite – Class::DBI::Loader SQLite Implementation."
---

<p>Class::DBI::Loader::SQLite – Class::DBI::Loader SQLite Implementation.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::DBI::Loader;
  # $loader is a Class::DBI::Loader::SQLite
  my $loader = Class::DBI::Loader-&gt;new(
    dsn       =&gt; "dbi:SQLite:dbname=/path/to/dbfile",
    namespace =&gt; "Data",
  );
  my $class = $loader-&gt;find_class('film'); # $class =&gt; Data::Film
  my $obj = $class-&gt;retrieve(1);</code></pre><h2>DESCRIPTION</h2>
<p>Multi-column primary keys are supported. It's also fine to define multi-column foreign keys, but they will be ignored because Class::DBI does not support them.</p>
<p>See Class::DBI::Loader, Class::DBI::Loader::Generic.</p> <h2>SEE ALSO</h2>
<p>Class::DBI::Loader, Class::DBI::Loader::Generic</p>
