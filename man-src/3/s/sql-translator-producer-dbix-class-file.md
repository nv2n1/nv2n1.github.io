---
title: "SQL::Translator::Producer::DBIx::Class::File(3)"
name: "sql-translator-producer-dbix-class-file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-dbix-class-file/"
description: "SQL::Translator::Producer::DBIx::Class::File – DBIx::Class file producer"
---

<p>SQL::Translator::Producer::DBIx::Class::File – DBIx::Class file producer</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $t = SQL::Translator-&gt;new( parser =&gt; '...',
                                producer =&gt; 'DBIx::Class::File' );
  print $translator-&gt;translate( $file );</code></pre><h2>DESCRIPTION</h2>
<p>Creates a DBIx::Class::Schema for use with DBIx::Class</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
