---
title: "HTML::FormHandler::Model::CDBI(3)"
name: "html-formhandler-model-cdbi"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-model-cdbi/"
description: "HTML::FormHandler::Model::CDBI – Class::DBI model class (non-functioning)"
---

<p>HTML::FormHandler::Model::CDBI – Class::DBI model class (non-functioning)</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApplication::Form::User;
    use strict;
    use base 'HTML::FormHandler::Model::CDBI';
    # Associate this form with a CDBI class
    has '+item_class' =&gt; ( default =&gt; 'MyDB::User' );
    # Define the fields that this form will operate on
    sub field_list {
        return {
            [
                name        =&gt; 'Text',
                age         =&gt; 'PosInteger',
                sex         =&gt; 'Select',
                birthdate   =&gt; 'DateTimeDMYHM',
            ]
        };
    }</code></pre><h2>DESCRIPTION</h2>
<p>A Class::DBI database model for HTML::FormHandler</p>
<p>I don't use CDBI, so this module almost certainly doesn't work. It is only being left here as a starting point in case somebody is interested in getting it to work.</p>
<p>Patches and tests gratefully accepted.</p> <h2>METHODS</h2> <h3>item_class</h3>
<p>The name of your database class.</p> <h3>init_item</h3>
<p>This is called first time $form-&gt;item is called. It does the equivalent of:</p>

<pre>    return $self-&gt;item_class-&gt;retrieve( $self-&gt;item_id );
</pre> <h3>guess_field_type</h3>
<p>Pass in a column and assigns field types. Must set $self-&gt;item_class to return the related item class. Returns the type in scalar context, returns the type and maybe the related table in list context.</p>
<p>Currently returns:</p>

<pre>    DateTime        - for a has_a relationship that isa DateTime
    Select          - for a has_a relationship
    Multiple        - for a has_many
    DateTime        - if the field ends in _time
    Text            - otherwise
</pre> <h3>lookup_options</h3>
<p>Returns a array reference of key/value pairs for the column passed in. Calls $field-&gt;label_column to get the column name to use as the label. The default is &quot;name&quot;. The labels are sorted by Perl's cmp sort.</p>
<p>If there is an &quot;active&quot; column then only active are included, with the exception being if the form (item) has currently selected the inactive item. This allows existing records that reference inactive items to still have those as valid select options. The inactive labels are formatted with brackets to indicate in the select list that they are inactive.</p>
<p>The active column name is determined by calling:</p>

<pre>    $active_col = $form-&gt;can( 'active_column' )
        ? $form-&gt;active_column
        : $field-&gt;active_column;
</pre>
<p>Which allows setting the name of the active column globally if your tables are consistently named (all lookup tables have the same column name to indicate they are active), or on a per-field basis.</p>
<p>In addition, if the foreign class is the same as the item's class (or the class returned by item_class) then options pointing to item are excluded. The reason for this is for a table column that points to the same table (self referenced), such as a &quot;parent&quot; column. The assumption is that a record cannot be its own parent.</p> <h3>init_value</h3>
<p>Populate $field-&gt;value with object ids from the CDBI object. If the column expands to more than one object then an array ref is set.</p> <h3>validate_model</h3>
<p>Validates fields that are dependent on the model. Currently, &quot;unique&quot; fields are checked to make sure they are unique.</p>
<p>This validation happens after other form validation. The form already has any field values entered in $field-&gt;value at this point.</p> <h3>validate_unique</h3>
<p>Checks that the value for the field is not currently in the database.</p> <h3>items_same</h3>
<p>Returns true if the two passed in cdbi objects are the same object. If both are undefined returns true.</p> <h3>obj_key</h3>
<p>returns a key for a given object, or undef if the object is undefined.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
