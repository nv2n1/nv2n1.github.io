---
title: "SQL::Translator::Schema::Field(3)"
name: "sql-translator-schema-field"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-schema-field/"
description: "SQL::Translator::Schema::Field – SQL::Translator field object"
---

<p>SQL::Translator::Schema::Field – SQL::Translator field object</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator::Schema::Field;
  my $field = SQL::Translator::Schema::Field-&gt;new(
      name  =&gt; 'foo',
      table =&gt; $table,
  );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SQL::Translator::Schema::Field&quot; is the field object.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Object constructor.</p>

<pre>  my $field = SQL::Translator::Schema::Field-&gt;new(
      name  =&gt; 'foo',
      table =&gt; $table,
  );
</pre> <h3>comments</h3>
<p>Get or set the comments on a field. May be called several times to set and it will accumulate the comments. Called in an array context, returns each comment individually; called in a scalar context, returns all the comments joined on newlines.</p>

<pre>  $field-&gt;comments('foo');
  $field-&gt;comments('bar');
  print join( ', ', $field-&gt;comments ); # prints &quot;foo, bar&quot;
</pre> <h3>data_type</h3>
<p>Get or set the field's data type.</p>

<pre>  my $data_type = $field-&gt;data_type('integer');
</pre> <h3>sql_data_type</h3>
<p>Constant from DBI package representing this data type. See &quot;DBI Constants&quot; in DBI for more details.</p> <h3>default_value</h3>
<p>Get or set the field's default value. Will return undef if not defined and could return the empty string (it's a valid default value), so don't assume an error like other methods.</p>

<pre>  my $default = $field-&gt;default_value('foo');
</pre> <h3>foreign_key_reference</h3>
<p>Get or set the field's foreign key reference;</p>

<pre>  my $constraint = $field-&gt;foreign_key_reference( $constraint );
</pre> <h3>is_auto_increment</h3>
<p>Get or set the field's &quot;is_auto_increment&quot; attribute.</p>

<pre>  my $is_auto = $field-&gt;is_auto_increment(1);
</pre> <h3>is_foreign_key</h3>
<p>Returns whether or not the field is a foreign key.</p>

<pre>  my $is_fk = $field-&gt;is_foreign_key;
</pre> <h3>is_nullable</h3>
<p>Get or set whether the field can be null. If not defined, then returns &quot;1&quot; (assumes the field can be null). The argument is evaluated by Perl for True or False, so the following are equivalent:</p>

<pre>  $is_nullable = $field-&gt;is_nullable(0);
  $is_nullable = $field-&gt;is_nullable('');
  $is_nullable = $field-&gt;is_nullable('0');
</pre>
<p>While this is technically a field constraint, it's probably easier to represent this as an attribute of the field. In order keep things consistent, any other constraint on the field (unique, primary, and foreign keys; checks) are represented as table constraints.</p> <h3>is_primary_key</h3>
<p>Get or set the field's &quot;is_primary_key&quot; attribute. Does not create a table constraint (should it?).</p>

<pre>  my $is_pk = $field-&gt;is_primary_key(1);
</pre> <h3>is_unique</h3>
<p>Determine whether the field has a UNIQUE constraint or not.</p>

<pre>  my $is_unique = $field-&gt;is_unique;
</pre> <h3>is_valid</h3>
<p>Determine whether the field is valid or not.</p>

<pre>  my $ok = $field-&gt;is_valid;
</pre> <h3>name</h3>
<p>Get or set the field's name.</p>

<pre> my $name = $field-&gt;name('foo');
</pre>
<p>The field object will also stringify to its name.</p>

<pre> my $setter_name = &quot;set_$field&quot;;
</pre>
<p>Errors (&quot;No field name&quot;) if you try to set a blank name.</p> <h3>full_name</h3>
<p>Read only method to return the fields name with its table name pre-pended. e.g. &quot;person.foo&quot;.</p> <h3>order</h3>
<p>Get or set the field's order.</p>

<pre>  my $order = $field-&gt;order(3);
</pre> <h3>schema</h3>
<p>Shortcut to get the fields schema ($field-&gt;table-&gt;schema) or undef if it doesn't have one.</p>

<pre>  my $schema = $field-&gt;schema;
</pre> <h3>size</h3>
<p>Get or set the field's size. Accepts a string, array or arrayref of numbers and returns a string.</p>

<pre>  $field-&gt;size( 30 );
  $field-&gt;size( [ 255 ] );
  $size = $field-&gt;size( 10, 2 );
  print $size; # prints &quot;10,2&quot;
  $size = $field-&gt;size( '10, 2' );
  print $size; # prints &quot;10,2&quot;
</pre> <h3>table</h3>
<p>Get or set the field's table object. As the table object stringifies this can also be used to get the table name.</p>

<pre>  my $table = $field-&gt;table;
  print &quot;Table name: $table&quot;;
</pre> <h3>parsed_field</h3>
<p>Returns the field exactly as the parser found it</p> <h3>equals</h3>
<p>Determines if this field is the same as another</p>

<pre>  my $isIdentical = $field1-&gt;equals( $field2 );
</pre> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
