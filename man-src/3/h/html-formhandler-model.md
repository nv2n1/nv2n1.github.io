---
title: "HTML::FormHandler::Model(3)"
name: "html-formhandler-model"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-model/"
description: "HTML::FormHandler::Model – default model base class"
---

<p>HTML::FormHandler::Model – default model base class</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>This class defines the base attributes for FormHandler model classes. It is not used directly.</p><h2>DESCRIPTION</h2>
<p>This is an empty base class that defines methods called by HTML::FormHandler to support interfacing forms with a data store such as a database.</p>
<p>This module provides instructions on methods to override to create a HTML::FormHandler::Model class to work with a specific object relational mapping (ORM) tool.</p> <h2>METHODS</h2> <h3>item, build_item</h3>
<p>The &quot;item&quot; is initialized with &quot;build_item&quot; the first time $form-&gt;item is called. &quot;item&quot; must be defined in the model class to fetch the object based on the item id. It should return the item's object. Column values are fetched and updated by calling methods on the returned object.</p>
<p>For example, with Class::DBI you might return:</p>

<pre>    return $self-&gt;item_class-&gt;retrieve( $self-&gt;item_id );
</pre> <h3>item_id</h3>
<p>The id (primary key) of the item (object) that the form is updating or has just created. The model class should have a build_item method that can fetch the object from the item_class for this id.</p> <h3>item_class</h3>
<p>&quot;item_class&quot; sets and returns a value used by the model class to access the ORM class related to a form.</p>
<p>For example:</p>

<pre>   has '+item_class' =&gt; ( default =&gt; 'User' );
</pre>
<p>This gives the model class a way to access the data store. If this is not a fixed value (as above) then do not define the method in your subclass and instead set the value when the form is created:</p>

<pre>    my $form = MyApp::Form::Users-&gt;new( item_class =&gt; $class );
</pre>
<p>The value can be any scalar (or object) needed by the specific ORM to access the data related to the form.</p>
<p>A builder for 'item_class' might be to return the class of the 'item'.</p> <h3>guess_field_type</h3>
<p>Returns the guessed field type. The field name is passed as the first argument. This is only required if using &quot;Auto&quot; type of fields in your form classes. You could override this in your form class, for example, if you use a field naming convention that indicates the field type.</p>
<p>The metadata info about the columns can be used to assign types.</p> <h3>lookup_options</h3>
<p>Retrieve possible options for a given select field from the database. The default method returns undef.</p>
<p>Returns an array reference of key/value pairs for the column passed in. These values are used for the values and labels for field types that provide a list of options to select from (e.g. Select, Multiple).</p>
<p>A 'Select' type field (or a field that inherits from HTML::FormHandler::Field::Select) can set a number of scalars that control how options are looked up:</p>

<pre>    label_column()          - column that holds the label
    active_column()         - column that indicates if a row is acitve
    sort_column()           - column used for sorting the options
</pre>
<p>The default for label_column is &quot;name&quot;.</p> <h3>validate_model</h3>
<p>Validates fields that are dependent on the model. This is called via the validation process and the model class must at least validate &quot;unique&quot; constraints defined in the form class.</p>
<p>Any errors on a field found should be set by calling the field's add_error method:</p>

<pre>    $field-&gt;add_error('Value must be unique in the database');
</pre>
<p>The default method does nothing.</p> <h3>clear_model</h3>
<p>Clear out any dynamic data for persistent object</p> <h3>update_model</h3>
<p>Update the model with validated fields</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
