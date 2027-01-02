---
title: "HTML::FormHandler::TraitFor::Model::DBIC(3)"
name: "html-formhandler-traitfor-model-dbic"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-traitfor-model-dbic/"
description: "HTML::FormHandler::TraitFor::Model::DBIC – model role that interfaces with DBIx::Class"
---

<p>HTML::FormHandler::TraitFor::Model::DBIC – model role that interfaces with DBIx::Class</p> <h2>VERSION</h2>
<p>version 0.29</p> <h2>SYNOPSIS</h2>
<p>Subclass your form from HTML::FormHandler::Model::DBIC:</p><pre><code>    package MyApp::Form::User;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler::Model::DBIC';</code></pre><p>or apply as a role to FormHandler class:</p><pre><code>   package MyApp::Form::User;
   use HTML::FormHandler::Moose;
   extends 'HTML::FormHandler';
   with 'HTML::FormHandler::TraitFor::Model::DBIC';</code></pre><h2>DESCRIPTION</h2>
<p>This is a separate DBIx::Class model role for HTML::FormHandler. It will handle normal DBIC column accessors and a number of DBIC relationships. It will save form fields automatically to the database. The distribution contains a form generator (HTML::FormHandler::Generator::DBIC). An example application can be found on github at http://github.com/gshank/formhandler-example.</p>
<p>HTML::FormHandler::TraitFor::DBICFields can be used to auto-generate forms from a DBIC result.</p>

<pre>    my $book = $schema-&gt;resultset('Book')-&gt;find(1);
    my $form = HTML::FormHandler::Model::DBIC-&gt;new_with_traits(
       traits =&gt; ['HTML::FormHandler::TraitFor::DBICFields'],
       field_list =&gt; [ 'submit' =&gt; { type =&gt; 'Submit', value =&gt; 'Save', order =&gt; 99 } ],
       item =&gt; $book );
</pre>
<p>This model supports using DBIx::Class result_source accessors just as if they were standard columns. Forms that need to do custom updating usually will subclass or use an 'around' method modifier on the 'update_model' method.</p>
<p>There are two ways to get a valid DBIC model. The first way is to set:</p>

<pre>   item_id (primary key)
   item_class (source name)
   schema
</pre>
<p>The 'item_class' is usually set in the form class:</p>

<pre>    # Associate this form with a DBIx::Class result class
    has '+item_class' =&gt; ( default =&gt; 'User' ); # 'User' is the DBIC source_name
</pre>
<p>The 'item_id' and 'schema' must be passed in when the form is used in your controller.</p>

<pre>   $form-&gt;process( item_id =&gt; $id, schema =&gt; $c-&gt;model('DB')-&gt;schema,
                   params =&gt; $c-&gt;req-&gt;params );
</pre>
<p>If the item_id is not defined, then a new record will be created.</p>
<p>The second way is to pass in a DBIx::Class row, or 'item';</p>

<pre>   $form-&gt;process( item =&gt; $row, params =&gt; $c-&gt;req-&gt;params );
</pre>
<p>The 'item_id', 'item_class', and 'schema' will be derived from the 'item'. For a new row (such as on a 'create' ), you can use new_result:</p>

<pre>   my $item = $c-&gt;model('DB::Book')-&gt;new_result({});
   $form-&gt;process( item =&gt; $item, params =&gt; $c-&gt;req-&gt;params );
</pre>
<p>The accessor names of the fields in your form should match column, relationship, or accessor names in your DBIx::Class result source. Usually the field name and accessor are the same, but they may be different.</p> <h2>DBIC Relationships</h2> <h3>belongs_to</h3>
<p>Single Select fields will handle 'belongs_to' relationships, where the related table is used to construct a selection list from the database.</p> <h3>many_to_many</h3>
<p>Multiple Select fields use a 'many_to_many' pseudo-relation to retrieve the selection list from the database.</p>

<pre>   has_field 'roles' =&gt; (
      type =&gt; 'Multiple',
      label_column =&gt; 'role',
   );
</pre>
<p>You need to supply 'label_column' to indicate which column should be used as label.</p>
<p>A Compound field can represent a single relation. A Repeatable field will map onto a multiple relationship.</p>
<p>More information is available from:</p>
<p>HTML::FormHandler</p>
<p>HTML::FormHandler::Manual</p>
<p>HTML::FormHandler::Field</p> <h2>METHODS</h2> <h3>schema</h3>
<p>Stores the schema that is either passed in, created from the model name in the controller, or created from the Catalyst context and the item_class in the plugin.</p> <h3>validate_model</h3>
<p>The place to put validation that requires database-specific lookups. Subclass this method in your form. Validation of unique fields is called from this method.</p> <h3>update_model</h3>
<p>Updates the database. If you want to do some extra database processing (such as updating a related table) this is the method to subclass in your form.</p>
<p>This routine allows the use of non-database (non-column, non-relationship) accessors in your result source class. It identifies form fields as column, relationship, select, multiple, or other. Column and other fields are processed and update is called on the row. Then relationships are processed.</p>
<p>If the row doesn't exist (no primary key or row object was passed in), then a row is created.</p> <h3>lookup_options</h3>
<p>This method is used with &quot;Single&quot; and &quot;Multiple&quot; field select lists (&quot;single&quot;, &quot;filter&quot;, and &quot;multi&quot; relationships). It returns an array reference of key/value pairs for the column passed in. The column name defined in $field-&gt;label_column will be used as the label. The default label_column is &quot;name&quot;. The labels are sorted by Perl's cmp sort.</p>
<p>If there is an &quot;active&quot; column then only active values are included, except if the form (item) has currently selected the inactive item. This allows existing records that reference inactive items to still have those as valid select options. The inactive labels are formatted with brackets to indicate in the select list that they are inactive.</p>
<p>The active column name is determined by calling: <br/> $active_col = $form-&gt;can( 'active_column' ) <br/> ? $form-&gt;active_column <br/> : $field-&gt;active_column;</p>
<p>This allows setting the name of the active column globally if your tables are consistantly named (all lookup tables have the same column name to indicate they are active), or on a per-field basis.</p>
<p>The column to use for sorting the list is specified with &quot;sort_column&quot;. The currently selected values in a Multiple list are grouped at the top (by the Multiple field class).</p> <h3>init_value</h3>
<p>This method sets a field's initial value. it is set when values are initially loaded from an item, init_object or field defaults.</p> <h3>validate_unique</h3>
<p>For fields that are marked &quot;unique&quot;, checks the database for uniqueness. The unique constraints registered in the DBIC result source (see &quot;add_unique_constraint&quot; in DBIx::Class::ResultSource) will also be inspected for uniqueness unless the field's 'unique' attribute is set to false. Alternatively, you can use the &quot;unique_constraints&quot; attribute to limit uniqueness checking to only a select group of unique constraints. Error messages can be specified in the &quot;unique_messages&quot; attribute. Here's an example where you might want to specify a unique widget name for a given department:</p>

<pre>   has '+unique_constraints' =&gt; ( default =&gt; sub { ['department_widget_name'] } );
   has '+unique_messages' =&gt; (
      default =&gt; sub {
         { department_widget_name =&gt; &quot;Please choose a unique widget name for this department&quot; };
      }
   );
</pre> <h3>source</h3>
<p>Returns a DBIx::Class::ResultSource object for this Result Class.</p> <h3>resultset</h3>
<p>This method returns a resultset from the &quot;item_class&quot; specified in the form (&quot;$schema-&gt;resultset( $form-&gt;item_class )&quot;)</p> <h2>Attributes</h2>
<dl> 
<dt>schema</dt> 
 
<dt>source_name</dt> 
 
<dt>unique_constraints</dt> 
 
<dt>unique_messages</dt> 
 
<dt>ru_flags</dt> 
<dd>DBIx::Class::ResultSet::RecursiveUpdate is used to interface with DBIx::Class. By default, the flag 'unknown_params_ok' is passed in. The 'ru_flags' attribute is a hashref, and also provides 'set_ru_flag'.</dd>
</dl> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
