---
title: "SQL::Translator::Diff(3)"
name: "sql-translator-diff"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-diff/"
description: "SQL::Translator::Diff – determine differences between two schemas"
---

<p>SQL::Translator::Diff – determine differences between two schemas</p> <h2>DESCRIPTION</h2>
<p>Takes two input SQL::Translator::Schemas (or SQL files) and produces ALTER statements to make them the same</p> <h2>SNYOPSIS</h2>
<p>Simplest usage:</p>

<pre> use SQL::Translator::Diff;
 my $sql = SQL::Translator::Diff::schema_diff($source_schema, 'MySQL', $target_schema, 'MySQL', $options_hash)
</pre>
<p>OO usage:</p>

<pre> use SQL::Translator::Diff;
 my $diff = SQL::Translator::Diff-&gt;new({
   output_db     =&gt; 'MySQL',
   source_schema =&gt; $source_schema,
   target_schema =&gt; $target_schema,
   %$options_hash,
 })-&gt;compute_differences-&gt;produce_diff_sql;
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>ignore_index_names</b></dt> 
<dd>Match indexes based on types and fields, ignoring name.</dd> 
<dt><b>ignore_constraint_names</b></dt> 
<dd>Match constrains based on types, fields and tables, ignoring name.</dd> 
<dt><b>output_db</b></dt> 
<dd>Which producer to use to produce the output.</dd> 
<dt><b>case_insensitive</b></dt> 
<dd>Ignore case of table, field, index and constraint names when comparing</dd> 
<dt><b>no_batch_alters</b></dt> 
<dd>Produce each alter as a distinct &quot;ALTER TABLE&quot; statement even if the producer supports the ability to do all alters for a table as one statement.</dd> 
<dt><b>ignore_missing_methods</b></dt> 
<dd>If the diff would need a method that is missing from the producer, just emit a comment showing the method is missing, rather than dieing with an error</dd> 
<dt><b>sqlt_args</b></dt> 
<dd>Hash of extra arguments passed to &quot;new&quot; in SQL::Translator and the below &quot;PRODUCER FUNCTIONS&quot;.</dd>
</dl> <h2>PRODUCER FUNCTIONS</h2>
<p>The following producer functions should be implemented for completeness. If any of them are needed for a given diff, but not found, an error will be thrown.</p>
<ul> <li>&quot;alter_create_constraint($con, $args)&quot;</li> <li>&quot;alter_drop_constraint($con, $args)&quot;</li> <li>&quot;alter_create_index($idx, $args)&quot;</li> <li>&quot;alter_drop_index($idx, $args)&quot;</li> <li>&quot;add_field($fld, $args)&quot;</li> <li>&quot;alter_field($old_fld, $new_fld, $args)&quot;</li> <li>&quot;rename_field($old_fld, $new_fld, $args)&quot;</li> <li>&quot;drop_field($fld, $args)&quot;</li> <li>&quot;alter_table($table, $args)&quot;</li> <li>&quot;drop_table($table, $args)&quot;</li> <li>&quot;rename_table($old_table, $new_table, $args)&quot; (optional)</li> <li>&quot;batch_alter_table($table, $hash, $args)&quot; (optional) <p>If the producer supports &quot;batch_alter_table&quot;, it will be called with the table to alter and a hash, the keys of which will be the method names listed above; values will be arrays of fields or constraints to operate on. In the case of the field functions that take two arguments this will appear as an array reference.</p> <p>I.e. the hash might look something like the following:</p>  <pre> {
   alter_create_constraint =&gt; [ $constraint1, $constraint2 ],
   add_field   =&gt; [ $field ],
   alter_field =&gt; [ [$old_field, $new_field] ]
 }
    </pre> </li> <li>preprocess_schema($schema) (optional) <p>&quot;preprocess_schema&quot; is called by the Diff code to allow the producer to normalize any data it needs to first. For example, the MySQL producer uses this method to ensure that FK constraint names are unique.</p> <p>Basicaly any changes that need to be made to produce the SQL file for the schema should be done here, so that a diff between a parsed SQL file and (say) a parsed DBIx::Class::Schema object will be sane.</p> <p>(As an aside, DBIx::Class, for instance, uses the presence of a &quot;preprocess_schema&quot; function on the producer to know that it can diff between the previous SQL file and its own internal representation. Without this method on th producer it will diff the two SQL files which is slower, but known to work better on old-style producers.)</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Original Author(s) unknown.</p>
<p>Refactor/re-write and more comprehensive tests by Ash Berlin &quot;ash@cpan.org&quot;.</p>
<p>Redevelopment sponsored by Takkle Inc.</p>
