---
title: "SQL::Translator::Schema::Constraint(3)"
name: "sql-translator-schema-constraint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-schema-constraint/"
description: "SQL::Translator::Schema::Constraint – SQL::Translator constraint object"
---

<p>SQL::Translator::Schema::Constraint – SQL::Translator constraint object</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator::Schema::Constraint;
  my $constraint = SQL::Translator::Schema::Constraint-&gt;new(
      name   =&gt; 'foo',
      fields =&gt; [ id ],
      type   =&gt; PRIMARY_KEY,
  );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SQL::Translator::Schema::Constraint&quot; is the constraint object.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Object constructor.</p>

<pre>  my $schema           =  SQL::Translator::Schema::Constraint-&gt;new(
      table            =&gt; $table,        # table to which it belongs
      type             =&gt; 'foreign_key', # type of table constraint
      name             =&gt; 'fk_phone_id', # name of the constraint
      fields           =&gt; 'phone_id',    # field in the referring table
      reference_fields =&gt; 'phone_id',    # referenced field
      reference_table  =&gt; 'phone',       # referenced table
      match_type       =&gt; 'full',        # how to match
      on_delete        =&gt; 'cascade',     # what to do on deletes
      on_update        =&gt; '',            # what to do on updates
  );
</pre> <h3>deferrable</h3>
<p>Get or set whether the constraint is deferrable. If not defined, then returns &quot;1.&quot; The argument is evaluated by Perl for True or False, so the following are equivalent:</p>

<pre>  $deferrable = $field-&gt;deferrable(0);
  $deferrable = $field-&gt;deferrable('');
  $deferrable = $field-&gt;deferrable('0');
</pre> <h3>expression</h3>
<p>Gets and set the expression used in a CHECK constraint.</p>

<pre>  my $expression = $constraint-&gt;expression('...');
</pre> <h3>is_valid</h3>
<p>Determine whether the constraint is valid or not.</p>

<pre>  my $ok = $constraint-&gt;is_valid;
</pre> <h3>fields</h3>
<p>Gets and set the fields the constraint is on. Accepts a string, list or arrayref; returns an array or array reference. Will unique the field names and keep them in order by the first occurrence of a field name.</p>
<p>The fields are returned as Field objects if they exist or as plain names if not. (If you just want the names and want to avoid the Field's overload magic use &quot;field_names&quot;).</p>
<p>Returns undef or an empty list if the constraint has no fields set.</p>

<pre>  $constraint-&gt;fields('id');
  $constraint-&gt;fields('id', 'name');
  $constraint-&gt;fields( 'id, name' );
  $constraint-&gt;fields( [ 'id', 'name' ] );
  $constraint-&gt;fields( qw[ id name ] );
  my @fields = $constraint-&gt;fields;
</pre> <h3>field_names</h3>
<p>Read-only method to return a list or array ref of the field names. Returns undef or an empty list if the constraint has no fields set. Useful if you want to avoid the overload magic of the Field objects returned by the fields method.</p>

<pre>  my @names = $constraint-&gt;field_names;
</pre> <h3>match_type</h3>
<p>Get or set the constraint's match_type. Only valid values are &quot;full&quot; &quot;partial&quot; and &quot;simple&quot;</p>

<pre>  my $match_type = $constraint-&gt;match_type('FULL');
</pre> <h3>name</h3>
<p>Get or set the constraint's name.</p>

<pre>  my $name = $constraint-&gt;name('foo');
</pre> <h3>options</h3>
<p>Gets or adds to the constraints's options (e.g., &quot;INITIALLY IMMEDIATE&quot;). Returns an array or array reference.</p>

<pre>  $constraint-&gt;options('NORELY');
  my @options = $constraint-&gt;options;
</pre> <h3>on_delete</h3>
<p>Get or set the constraint's &quot;on delete&quot; action.</p>

<pre>  my $action = $constraint-&gt;on_delete('cascade');
</pre> <h3>on_update</h3>
<p>Get or set the constraint's &quot;on update&quot; action.</p>

<pre>  my $action = $constraint-&gt;on_update('no action');
</pre> <h3>reference_fields</h3>
<p>Gets and set the fields in the referred table. Accepts a string, list or arrayref; returns an array or array reference.</p>

<pre>  $constraint-&gt;reference_fields('id');
  $constraint-&gt;reference_fields('id', 'name');
  $constraint-&gt;reference_fields( 'id, name' );
  $constraint-&gt;reference_fields( [ 'id', 'name' ] );
  $constraint-&gt;reference_fields( qw[ id name ] );
  my @reference_fields = $constraint-&gt;reference_fields;
</pre> <h3>reference_table</h3>
<p>Get or set the table referred to by the constraint.</p>

<pre>  my $reference_table = $constraint-&gt;reference_table('foo');
</pre> <h3>table</h3>
<p>Get or set the constraint's table object.</p>

<pre>  my $table = $field-&gt;table;
</pre> <h3>type</h3>
<p>Get or set the constraint's type.</p>

<pre>  my $type = $constraint-&gt;type( PRIMARY_KEY );
</pre> <h3>equals</h3>
<p>Determines if this constraint is the same as another</p>

<pre>  my $isIdentical = $constraint1-&gt;equals( $constraint2 );
</pre> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
