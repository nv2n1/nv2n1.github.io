---
title: "HTML::FormHandler::Manual::Database(3)"
name: "html-formhandler-manual-database"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-database/"
description: "HTML::FormHandler::Manual::Database – FormHandler use recipes"
---

<p>HTML::FormHandler::Manual::Database – FormHandler use recipes</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>Information on interfacing FormHandler forms and fields with a database. Also see HTML::FormHandler::TraitFor::Model::DBIC.</p><h2>Form Models</h2>
<p>For a database form, use a model base class that interfaces with the database, such as HTML::FormHandler::Model::DBIC, which needs to be installed as a separate package. There's also a sample 'object' model in HTML::FormHandler::Model::Object, which will update a simple object.</p>
<p>When using a database model, form field values for the row are retrieved from the database using the field 'accessor' attributes (defaults to field name) as database class accessors.</p>
<p>FormHandler will use relationships to populate single and multiple selection lists, and validate input. A 'single' relationship is processed by HTML::FormHandler::Field::Compound. A 'has_many' relationship is processed by HTML::FormHandler::Field::Repeatable.</p>
<p>Do not use database row method names, such as 'delete', as field names in a database form.</p>
<p>You can pass in either the primary key or a row object to the form. If a primary key (item_id) is passed in, you must also provide the schema. The model will use the item_class (DBIC source name) to fetch the row from the database. If you pass in a row object (item), the schema, item_class, and item_id will be set from the row.</p>
<p>Executing &quot;$form-&gt;process( item =&gt; $row, params =&gt; $params );&quot; will validate the parameters and then update or create the database row object.</p> <h2>Fields that map to database relationships</h2> <h3>Select</h3>
<p>A select field will automatically retrieve a select list from the database, if the proper column names are provided. Single selects handle 'belongs_to' relationships, where the related table is used to construct a selection list from the database.</p>
<p>See also HTML::FormHandler::Field::Select and 'lookup_options' in HTML::FormHandler::TraitFor::Model::DBIC.</p> <h3>Multiple Select</h3>
<p>A multiple select is either a 'Select' with multiple =&gt; 1 set, or a field of the 'Multiple' type. The name of a Multiple select which pulls options from the database automatically should be the name of the 'many_to_many' relationship. The 'value' of the field is derived from the 'has_many' part of the relationship.</p>
<p>The primary key is used for the 'id' of the select. The 'label' column of the select is assumed to be 'name'. If the label column has a different name, it must be specified with 'label_column'.</p>
<p>Pertinent attributes:</p>

<pre>   label_column
   active_column
   sort_column
</pre>
<p>See also HTML::FormHandler::Field::Select and HTML::FormHandler::Model::DBIC.</p> <h3>Compound fields</h3>
<p>A compound field represents a single relationship to another table. Although most compound relations can be handled without providing a primary key, in some circumstances you may need to provide a PrimaryKey field, or add extra values in update_model.</p>
<p>See also HTML::FormHandler::Field::Compound.</p>
<p>The default for compound fields is that if all subfields are empty, the value of the compound field is set to undef (null). For some types of relations, you may want to set the 'not_nullable' flag to force the field to contain all subfields anyway, such as when the related rows are not deleted when empty. See test t/compound/empty.t for a demonstration of the difference in output.</p> <h3>Repeatable fields</h3>
<p>The 'Repeatable' field type allows you to update arrays of columns from related tables easily. You will need to provide a 'PrimaryKey' hidden field in the compound field contained in the Repeatable.</p>

<pre>  has_field 'addresses' =&gt; ( type =&gt; 'Repeatable' );
  has_field 'addresses.address_id' =&gt; ( type =&gt; 'PrimaryKey' );
  has_field 'addresses.street';
  has_field 'addresses.city';
  has_field 'addresses.state';
</pre>
<p>There are some complications with creating Repeatable elements (with the PrimaryKey field set to undef) in a database and re-presenting the form. See HTML::FormHandler::Field::Repeatable for more info.</p> <h2>Flags</h2> <h3>writeonly</h3>
<p>Do not read the value from the 'item' when populating the form.</p> <h3>noupdate</h3>
<p>Do not update the database with this field, i.e. do not include it in &quot;$form-&gt;value&quot;.</p> <h2>Form generator</h2>
<p>A DBIC form generator is installed with the HTML::FormHandler::Model::DBIC package. See HTML::FormHandler::Generator::DBIC.</p>
<p>There's also a role, HTML::FormHandler::TraitFor::DBICFields, that allows simple form fields to be auto-generated from a DBIC result class.</p>

<pre>    my $form = HTML::FormHandler::Model::DBIC-&gt;new_with_traits(
        traits =&gt; ['HTML::FormHandler::TraitFor::DBICFields'],
        includes =&gt; ['title', 'author' ],
        field_list =&gt; [ 'submit' =&gt; { type =&gt; 'Submit', value =&gt; 'Save', order =&gt; 99 } ],
        item =&gt; $book );
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
