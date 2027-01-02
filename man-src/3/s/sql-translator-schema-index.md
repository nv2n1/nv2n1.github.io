---
title: "SQL::Translator::Schema::Index(3)"
name: "sql-translator-schema-index"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-schema-index/"
description: "SQL::Translator::Schema::Index – SQL::Translator index object"
---

<p>SQL::Translator::Schema::Index – SQL::Translator index object</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator::Schema::Index;
  my $index = SQL::Translator::Schema::Index-&gt;new(
      name   =&gt; 'foo',
      fields =&gt; [ id ],
      type   =&gt; 'unique',
  );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SQL::Translator::Schema::Index&quot; is the index object.</p>
<p>Primary and unique keys are table constraints, not indices.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Object constructor.</p>

<pre>  my $schema = SQL::Translator::Schema::Index-&gt;new;
</pre> <h3>fields</h3>
<p>Gets and set the fields the index is on. Accepts a string, list or arrayref; returns an array or array reference. Will unique the field names and keep them in order by the first occurrence of a field name.</p>

<pre>  $index-&gt;fields('id');
  $index-&gt;fields('id', 'name');
  $index-&gt;fields( 'id, name' );
  $index-&gt;fields( [ 'id', 'name' ] );
  $index-&gt;fields( qw[ id name ] );
  $index-&gt;fields(id =&gt; { name =&gt; 'name', order_by =&gt; 'ASC NULLS LAST' });
  my @fields = $index-&gt;fields;
</pre> <h3>is_valid</h3>
<p>Determine whether the index is valid or not.</p>

<pre>  my $ok = $index-&gt;is_valid;
</pre> <h3>name</h3>
<p>Get or set the index's name.</p>

<pre>  my $name = $index-&gt;name('foo');
</pre> <h3>options</h3>
<p>Get or set the index's options (e.g., &quot;using&quot; or &quot;where&quot; for PG). Returns an array or array reference.</p>

<pre>  my @options = $index-&gt;options;
</pre> <h3>table</h3>
<p>Get or set the index's table object.</p>

<pre>  my $table = $index-&gt;table;
</pre> <h3>type</h3>
<p>Get or set the index's type.</p>

<pre>  my $type = $index-&gt;type('unique');
</pre>
<p>Get or set the index's type.</p>
<p>Currently there are only four acceptable types: UNIQUE, NORMAL, FULL_TEXT, and SPATIAL. The latter two might be MySQL-specific. While both lowercase and uppercase types are acceptable input, this method returns the type in uppercase.</p> <h3>equals</h3>
<p>Determines if this index is the same as another</p>

<pre>  my $isIdentical = $index1-&gt;equals( $index2 );
</pre> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
