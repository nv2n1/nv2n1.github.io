---
title: "SQL::Translator::Schema(3)"
name: "sql-translator-schema"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-schema/"
description: "SQL::Translator::Schema – SQL::Translator schema object"
---

<p>SQL::Translator::Schema – SQL::Translator schema object</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator::Schema;
  my $schema   =  SQL::Translator::Schema-&gt;new(
      name     =&gt; 'Foo',
      database =&gt; 'MySQL',
  );
  my $table    = $schema-&gt;add_table( name =&gt; 'foo' );
  my $view     = $schema-&gt;add_view( name =&gt; 'bar', sql =&gt; '...' );</code></pre><h2>DESCSIPTION</h2>
<p>&quot;SQL::Translator::Schema&quot; is the object that accepts, validates, and returns the database structure.</p> <h2>METHODS</h2> <h3>as_graph_pm</h3>
<p>Returns a Graph::Directed object with the table names for nodes.</p> <h3>add_table</h3>
<p>Add a table object. Returns the new SQL::Translator::Schema::Table object. The &quot;name&quot; parameter is required. If you try to create a table with the same name as an existing table, you will get an error and the table will not be created.</p>

<pre>  my $t1 = $schema-&gt;add_table( name =&gt; 'foo' ) or die $schema-&gt;error;
  my $t2 = SQL::Translator::Schema::Table-&gt;new( name =&gt; 'bar' );
  $t2    = $schema-&gt;add_table( $table_bar ) or die $schema-&gt;error;
</pre> <h3>drop_table</h3>
<p>Remove a table from the schema. Returns the table object if the table was found and removed, an error otherwise. The single parameter can be either a table name or an SQL::Translator::Schema::Table object. The &quot;cascade&quot; parameter can be set to 1 to also drop all triggers on the table, default is 0.</p>

<pre>  $schema-&gt;drop_table('mytable');
  $schema-&gt;drop_table('mytable', cascade =&gt; 1);
</pre> <h3>add_procedure</h3>
<p>Add a procedure object. Returns the new SQL::Translator::Schema::Procedure object. The &quot;name&quot; parameter is required. If you try to create a procedure with the same name as an existing procedure, you will get an error and the procedure will not be created.</p>

<pre>  my $p1 = $schema-&gt;add_procedure( name =&gt; 'foo' );
  my $p2 = SQL::Translator::Schema::Procedure-&gt;new( name =&gt; 'bar' );
  $p2    = $schema-&gt;add_procedure( $procedure_bar ) or die $schema-&gt;error;
</pre> <h3>drop_procedure</h3>
<p>Remove a procedure from the schema. Returns the procedure object if the procedure was found and removed, an error otherwise. The single parameter can be either a procedure name or an SQL::Translator::Schema::Procedure object.</p>

<pre>  $schema-&gt;drop_procedure('myprocedure');
</pre> <h3>add_trigger</h3>
<p>Add a trigger object. Returns the new SQL::Translator::Schema::Trigger object. The &quot;name&quot; parameter is required. If you try to create a trigger with the same name as an existing trigger, you will get an error and the trigger will not be created.</p>

<pre>  my $t1 = $schema-&gt;add_trigger( name =&gt; 'foo' );
  my $t2 = SQL::Translator::Schema::Trigger-&gt;new( name =&gt; 'bar' );
  $t2    = $schema-&gt;add_trigger( $trigger_bar ) or die $schema-&gt;error;
</pre> <h3>drop_trigger</h3>
<p>Remove a trigger from the schema. Returns the trigger object if the trigger was found and removed, an error otherwise. The single parameter can be either a trigger name or an SQL::Translator::Schema::Trigger object.</p>

<pre>  $schema-&gt;drop_trigger('mytrigger');
</pre> <h3>add_view</h3>
<p>Add a view object. Returns the new SQL::Translator::Schema::View object. The &quot;name&quot; parameter is required. If you try to create a view with the same name as an existing view, you will get an error and the view will not be created.</p>

<pre>  my $v1 = $schema-&gt;add_view( name =&gt; 'foo' );
  my $v2 = SQL::Translator::Schema::View-&gt;new( name =&gt; 'bar' );
  $v2    = $schema-&gt;add_view( $view_bar ) or die $schema-&gt;error;
</pre> <h3>drop_view</h3>
<p>Remove a view from the schema. Returns the view object if the view was found and removed, an error otherwise. The single parameter can be either a view name or an SQL::Translator::Schema::View object.</p>

<pre>  $schema-&gt;drop_view('myview');
</pre> <h3>database</h3>
<p>Get or set the schema's database. (optional)</p>

<pre>  my $database = $schema-&gt;database('PostgreSQL');
</pre> <h3>is_valid</h3>
<p>Returns true if all the tables and views are valid.</p>

<pre>  my $ok = $schema-&gt;is_valid or die $schema-&gt;error;
</pre> <h3>get_procedure</h3>
<p>Returns a procedure by the name provided.</p>

<pre>  my $procedure = $schema-&gt;get_procedure('foo');
</pre> <h3>get_procedures</h3>
<p>Returns all the procedures as an array or array reference.</p>

<pre>  my @procedures = $schema-&gt;get_procedures;
</pre> <h3>get_table</h3>
<p>Returns a table by the name provided.</p>

<pre>  my $table = $schema-&gt;get_table('foo');
</pre> <h3>get_tables</h3>
<p>Returns all the tables as an array or array reference.</p>

<pre>  my @tables = $schema-&gt;get_tables;
</pre> <h3>get_trigger</h3>
<p>Returns a trigger by the name provided.</p>

<pre>  my $trigger = $schema-&gt;get_trigger('foo');
</pre> <h3>get_triggers</h3>
<p>Returns all the triggers as an array or array reference.</p>

<pre>  my @triggers = $schema-&gt;get_triggers;
</pre> <h3>get_view</h3>
<p>Returns a view by the name provided.</p>

<pre>  my $view = $schema-&gt;get_view('foo');
</pre> <h3>get_views</h3>
<p>Returns all the views as an array or array reference.</p>

<pre>  my @views = $schema-&gt;get_views;
</pre> <h3>make_natural_joins</h3>
<p>Creates foreign key relationships among like-named fields in different tables. Accepts the following arguments:</p>
<ul> <li>join_pk_only <p>A True or False argument which determines whether or not to perform the joins from primary keys to fields of the same name in other tables</p> </li> <li>skip_fields <p>A list of fields to skip in the joins</p> </li>
</ul>

<pre>  $schema-&gt;make_natural_joins(
      join_pk_only =&gt; 1,
      skip_fields  =&gt; 'name,department_id',
  );
</pre> <h3>name</h3>
<p>Get or set the schema's name. (optional)</p>

<pre>  my $schema_name = $schema-&gt;name('Foo Database');
</pre> <h3>translator</h3>
<p>Get the SQL::Translator instance that instantiated the parser.</p> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
