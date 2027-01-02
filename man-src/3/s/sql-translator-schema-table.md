---
title: "SQL::Translator::Schema::Table(3)"
name: "sql-translator-schema-table"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-schema-table/"
description: "SQL::Translator::Schema::Table – SQL::Translator table object"
---

<p>SQL::Translator::Schema::Table – SQL::Translator table object</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator::Schema::Table;
  my $table = SQL::Translator::Schema::Table-&gt;new( name =&gt; 'foo' );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SQL::Translator::Schema::Table&quot; is the table object.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Object constructor.</p>

<pre>  my $table  =  SQL::Translator::Schema::Table-&gt;new(
      schema =&gt; $schema,
      name   =&gt; 'foo',
  );
</pre> <h3>add_constraint</h3>
<p>Add a constraint to the table. Returns the newly created &quot;SQL::Translator::Schema::Constraint&quot; object.</p>

<pre>  my $c1     = $table-&gt;add_constraint(
      name   =&gt; 'pk',
      type   =&gt; PRIMARY_KEY,
      fields =&gt; [ 'foo_id' ],
  );
  my $c2 = SQL::Translator::Schema::Constraint-&gt;new( name =&gt; 'uniq' );
  $c2    = $table-&gt;add_constraint( $constraint );
</pre> <h3>drop_constraint</h3>
<p>Remove a constraint from the table. Returns the constraint object if the index was found and removed, an error otherwise. The single parameter can be either an index name or an &quot;SQL::Translator::Schema::Constraint&quot; object.</p>

<pre>  $table-&gt;drop_constraint('myconstraint');
</pre> <h3>add_index</h3>
<p>Add an index to the table. Returns the newly created &quot;SQL::Translator::Schema::Index&quot; object.</p>

<pre>  my $i1     = $table-&gt;add_index(
      name   =&gt; 'name',
      fields =&gt; [ 'name' ],
      type   =&gt; 'normal',
  );
  my $i2 = SQL::Translator::Schema::Index-&gt;new( name =&gt; 'id' );
  $i2    = $table-&gt;add_index( $index );
</pre> <h3>drop_index</h3>
<p>Remove an index from the table. Returns the index object if the index was found and removed, an error otherwise. The single parameter can be either an index name of an &quot;SQL::Translator::Schema::Index&quot; object.</p>

<pre>  $table-&gt;drop_index('myindex');
</pre> <h3>add_field</h3>
<p>Add an field to the table. Returns the newly created &quot;SQL::Translator::Schema::Field&quot; object. The &quot;name&quot; parameter is required. If you try to create a field with the same name as an existing field, you will get an error and the field will not be created.</p>

<pre>  my $f1        =  $table-&gt;add_field(
      name      =&gt; 'foo_id',
      data_type =&gt; 'integer',
      size      =&gt; 11,
  );
  my $f2     =  SQL::Translator::Schema::Field-&gt;new(
      name   =&gt; 'name',
      table  =&gt; $table,
  );
  $f2 = $table-&gt;add_field( $field2 ) or die $table-&gt;error;
</pre> <h3>drop_field</h3>
<p>Remove a field from the table. Returns the field object if the field was found and removed, an error otherwise. The single parameter can be either a field name or an &quot;SQL::Translator::Schema::Field&quot; object.</p>

<pre>  $table-&gt;drop_field('myfield');
</pre> <h3>comments</h3>
<p>Get or set the comments on a table. May be called several times to set and it will accumulate the comments. Called in an array context, returns each comment individually; called in a scalar context, returns all the comments joined on newlines.</p>

<pre>  $table-&gt;comments('foo');
  $table-&gt;comments('bar');
  print join( ', ', $table-&gt;comments ); # prints &quot;foo, bar&quot;
</pre> <h3>get_constraints</h3>
<p>Returns all the constraint objects as an array or array reference.</p>

<pre>  my @constraints = $table-&gt;get_constraints;
</pre> <h3>get_indices</h3>
<p>Returns all the index objects as an array or array reference.</p>

<pre>  my @indices = $table-&gt;get_indices;
</pre> <h3>get_field</h3>
<p>Returns a field by the name provided.</p>

<pre>  my $field = $table-&gt;get_field('foo');
</pre> <h3>get_fields</h3>
<p>Returns all the field objects as an array or array reference.</p>

<pre>  my @fields = $table-&gt;get_fields;
</pre> <h3>is_valid</h3>
<p>Determine whether the view is valid or not.</p>

<pre>  my $ok = $view-&gt;is_valid;
</pre> <h3>is_trivial_link</h3>
<p>True if table has no data (non-key) fields and only uses single key joins.</p> <h3>is_data</h3>
<p>Returns true if the table has some non-key fields.</p> <h3>can_link</h3>
<p>Determine whether the table can link two arg tables via many-to-many.</p>

<pre>  my $ok = $table-&gt;can_link($table1,$table2);
</pre> <h3>name</h3>
<p>Get or set the table's name.</p>
<p>Errors (&quot;No table name&quot;) if you try to set a blank name.</p>
<p>If provided an argument, checks the schema object for a table of that name and disallows the change if one exists (setting the error to &quot;Can't use table name &quot;%s&quot;: table exists&quot;).</p>

<pre>  my $table_name = $table-&gt;name('foo');
</pre> <h3>schema</h3>
<p>Get or set the table's schema object.</p>

<pre>  my $schema = $table-&gt;schema;
</pre> <h3>primary_key</h3>
<p>Gets or sets the table's primary key(s). Takes one or more field names (as a string, list or array[ref]) as an argument. If the field names are present, it will create a new PK if none exists, or it will add to the fields of an existing PK (and will unique the field names). Returns the &quot;SQL::Translator::Schema::Constraint&quot; object representing the primary key.</p>
<p>These are equivalent:</p>

<pre>  $table-&gt;primary_key('id');
  $table-&gt;primary_key(['name']);
  $table-&gt;primary_key('id','name']);
  $table-&gt;primary_key(['id','name']);
  $table-&gt;primary_key('id,name');
  $table-&gt;primary_key(qw[ id name ]);
  my $pk = $table-&gt;primary_key;
</pre> <h3>options</h3>
<p>Get or append to the table's options (e.g., table types for MySQL). Returns an array or array reference.</p>

<pre>  my @options = $table-&gt;options;
</pre> <h3>order</h3>
<p>Get or set the table's order.</p>

<pre>  my $order = $table-&gt;order(3);
</pre> <h3>field_names</h3>
<p>Read-only method to return a list or array ref of the field names. Returns undef or an empty list if the table has no fields set. Useful if you want to avoid the overload magic of the Field objects returned by the get_fields method.</p>

<pre>  my @names = $constraint-&gt;field_names;
</pre> <h3>equals</h3>
<p>Determines if this table is the same as another</p>

<pre>  my $isIdentical = $table1-&gt;equals( $table2 );
</pre> <h2>LOOKUP METHODS</h2>
<p>The following are a set of shortcut methods for getting commonly used lists of fields and constraints. They all return lists or array refs of Field or Constraint objects.</p>
<dl> 
<dt>pkey_fields</dt> 
<dd>The primary key fields.</dd> 
<dt>fkey_fields</dt> 
<dd>All foreign key fields.</dd> 
<dt>nonpkey_fields</dt> 
<dd>All the fields except the primary key.</dd> 
<dt>data_fields</dt> 
<dd>All non key fields.</dd> 
<dt>unique_fields</dt> 
<dd>All fields with unique constraints.</dd> 
<dt>unique_constraints</dt> 
<dd>All this tables unique constraints.</dd> 
<dt>fkey_constraints</dt> 
<dd>All this tables foreign key constraints. (See primary_key method to get the primary key constraint)</dd>
</dl> <h2>AUTHORS</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;, Allen Day &lt;allenday@ucla.edu&gt;.</p>
