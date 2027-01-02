---
title: "SQL::Translator::Schema::View(3)"
name: "sql-translator-schema-view"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-schema-view/"
description: "SQL::Translator::Schema::View – SQL::Translator view object"
---

<p>SQL::Translator::Schema::View – SQL::Translator view object</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator::Schema::View;
  my $view   = SQL::Translator::Schema::View-&gt;new(
      name   =&gt; 'foo',                      # name, required
      sql    =&gt; 'select id, name from foo', # SQL for view
      fields =&gt; 'id, name',                 # field names in view
  );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SQL::Translator::Schema::View&quot; is the view object.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Object constructor.</p>

<pre>  my $view = SQL::Translator::Schema::View-&gt;new;
</pre> <h3>fields</h3>
<p>Gets and set the fields the constraint is on. Accepts a string, list or arrayref; returns an array or array reference. Will unique the field names and keep them in order by the first occurrence of a field name.</p>

<pre>  $view-&gt;fields('id');
  $view-&gt;fields('id', 'name');
  $view-&gt;fields( 'id, name' );
  $view-&gt;fields( [ 'id', 'name' ] );
  $view-&gt;fields( qw[ id name ] );
  my @fields = $view-&gt;fields;
</pre> <h3>tables</h3>
<p>Gets and set the tables the SELECT mentions. Accepts a string, list or arrayref; returns an array or array reference. Will unique the table names and keep them in order by the first occurrence of a field name.</p>

<pre>  $view-&gt;tables('foo');
  $view-&gt;tables('foo', 'bar');
  $view-&gt;tables( 'foo, bar' );
  $view-&gt;tables( [ 'foo', 'bar' ] );
  $view-&gt;tables( qw[ foo bar ] );
  my @tables = $view-&gt;tables;
</pre> <h3>options</h3>
<p>Gets or appends a list of options on the view.</p>

<pre>  $view-&gt;options('ALGORITHM=UNDEFINED');
  my @options = $view-&gt;options;
</pre> <h3>is_valid</h3>
<p>Determine whether the view is valid or not.</p>

<pre>  my $ok = $view-&gt;is_valid;
</pre> <h3>name</h3>
<p>Get or set the view's name.</p>

<pre>  my $name = $view-&gt;name('foo');
</pre> <h3>order</h3>
<p>Get or set the view's order.</p>

<pre>  my $order = $view-&gt;order(3);
</pre> <h3>sql</h3>
<p>Get or set the view's SQL.</p>

<pre>  my $sql = $view-&gt;sql('select * from foo');
</pre> <h3>schema</h3>
<p>Get or set the view's schema object.</p>

<pre>  $view-&gt;schema( $schema );
  my $schema = $view-&gt;schema;
</pre> <h3>equals</h3>
<p>Determines if this view is the same as another</p>

<pre>  my $isIdentical = $view1-&gt;equals( $view2 );
</pre> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
