---
title: "SQL::Translator::Schema::Procedure(3)"
name: "sql-translator-schema-procedure"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-schema-procedure/"
description: "SQL::Translator::Schema::Procedure – SQL::Translator procedure object"
---

<p>SQL::Translator::Schema::Procedure – SQL::Translator procedure object</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator::Schema::Procedure;
  my $procedure  = SQL::Translator::Schema::Procedure-&gt;new(
      name       =&gt; 'foo',
      sql        =&gt; 'CREATE PROC foo AS SELECT * FROM bar',
      parameters =&gt; 'foo,bar',
      owner      =&gt; 'nomar',
      comments   =&gt; 'blah blah blah',
      schema     =&gt; $schema,
  );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SQL::Translator::Schema::Procedure&quot; is a class for dealing with stored procedures (and possibly other pieces of nameable SQL code?).</p> <h2>METHODS</h2> <h3>new</h3>
<p>Object constructor.</p>

<pre>  my $schema = SQL::Translator::Schema::Procedure-&gt;new;
</pre> <h3>parameters</h3>
<p>Gets and set the parameters of the stored procedure.</p>

<pre>  $procedure-&gt;parameters('id');
  $procedure-&gt;parameters('id', 'name');
  $procedure-&gt;parameters( 'id, name' );
  $procedure-&gt;parameters( [ 'id', 'name' ] );
  $procedure-&gt;parameters( qw[ id name ] );
  my @parameters = $procedure-&gt;parameters;
</pre> <h3>name</h3>
<p>Get or set the procedure's name.</p>

<pre>  $procedure-&gt;name('foo');
  my $name = $procedure-&gt;name;
</pre> <h3>sql</h3>
<p>Get or set the procedure's SQL.</p>

<pre>  $procedure-&gt;sql('select * from foo');
  my $sql = $procedure-&gt;sql;
</pre> <h3>order</h3>
<p>Get or set the order of the procedure.</p>

<pre>  $procedure-&gt;order( 3 );
  my $order = $procedure-&gt;order;
</pre> <h3>owner</h3>
<p>Get or set the owner of the procedure.</p>

<pre>  $procedure-&gt;owner('nomar');
  my $sql = $procedure-&gt;owner;
</pre> <h3>comments</h3>
<p>Get or set the comments on a procedure.</p>

<pre>  $procedure-&gt;comments('foo');
  $procedure-&gt;comments('bar');
  print join( ', ', $procedure-&gt;comments ); # prints &quot;foo, bar&quot;
</pre> <h3>schema</h3>
<p>Get or set the procedures's schema object.</p>

<pre>  $procedure-&gt;schema( $schema );
  my $schema = $procedure-&gt;schema;
</pre> <h3>equals</h3>
<p>Determines if this procedure is the same as another</p>

<pre>  my $isIdentical = $procedure1-&gt;equals( $procedure2 );
</pre> <h2>AUTHORS</h2>
<p>Ken Youens-Clark &lt;kclark@cshl.org&gt;, Paul Harrington &lt;Paul-Harrington@deshaw.com&gt;.</p>
