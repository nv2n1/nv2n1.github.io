---
title: "Class::DBI::SQL::Transformer(3)"
name: "class-dbi-sql-transformer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-sql-transformer/"
description: "Class::DBI::SQL::Transformer – Transform SQL"
---

<p>Class::DBI::SQL::Transformer – Transform SQL</p> <h2>SYNOPSIS</h2>
<pre><code>  my $trans = $tclass-&gt;new($self, $sql, @args);
  return $self-&gt;SUPER::transform_sql($trans-&gt;sql =&gt; $trans-&gt;args);</code></pre><h2>DESCRIPTION</h2>
<p>Class::DBI hooks into the <b>transform_sql()</b> method in Ima::DBI to provide its own SQL extensions. Class::DBI::SQL::Transformer does the heavy lifting of these transformations.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $trans = $tclass-&gt;new($self, $sql, @args);
</pre>
<p>Create a new transformer for the SQL and arguments that will be used with the given object (or class).</p> <h3>sql / args</h3>
<pre>  my $sql = $trans-&gt;sql;
  my @args = $trans-&gt;args;
</pre>
<p>The transformed SQL and args.</p>
