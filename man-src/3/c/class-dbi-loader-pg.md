---
title: "Class::DBI::Loader::Pg(3)"
name: "class-dbi-loader-pg"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-loader-pg/"
description: "Class::DBI::Loader::Pg – Class::DBI::Loader Postgres Implementation."
---

<p>Class::DBI::Loader::Pg – Class::DBI::Loader Postgres Implementation.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::DBI::Loader;
  # $loader is a Class::DBI::Loader::Pg
  my $loader = Class::DBI::Loader-&gt;new(
    dsn       =&gt; "dbi:Pg:dbname=dbname",
    user      =&gt; "postgres",
    password  =&gt; "",
    namespace =&gt; "Data",
  );
  my $class = $loader-&gt;find_class('film'); # $class =&gt; Data::Film
  my $obj = $class-&gt;retrieve(1);</code></pre><h2>DESCRIPTION</h2>
<p>See Class::DBI::Loader, Class::DBI::Loader::Generic.</p> <h2>SEE ALSO</h2>
<p>Class::DBI::Loader, Class::DBI::Loader::Generic</p>
