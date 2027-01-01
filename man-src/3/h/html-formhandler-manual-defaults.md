---
title: "HTML::FormHandler::Manual::Defaults(3)"
name: "html-formhandler-manual-defaults"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-defaults/"
description: "HTML::FormHandler::Manual::Defaults – form defaults documentation"
---

<p>HTML::FormHandler::Manual::Defaults – form defaults documentation</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>How to set defaults for your fields.</p><h2>Defaults</h2>
<p>Defaults for form fields come from a number of different places. The simplest way to set a field's default is on the field definition:</p>

<pre>   has_field 'foo' =&gt; ( type =&gt; 'Text', default =&gt; 'my_foo' );
   has_field 'select_many' =&gt; ( type =&gt; 'Multiple', default =&gt; [1, 2, 3] );
</pre>
<p>You can also set the default for a field with a method in the form with the name 'default_&lt;field_name&gt;', where any periods in the field name are replaced with underscores.</p>

<pre>   has_field 'foo';
   sub default_foo { 'my_default' }
</pre>
<p>Like other field attributes, the 'default' attribute can be modified on new with the 'field_list' attribute, or on 'process' with the 'update_field_list' parameter (or the shorthand form 'defaults').</p>

<pre>   my $form =&gt; MyApp::Form-&gt;new( field_list =&gt; { '+foo' =&gt; { default =&gt; 'my_foo' } } );
   $form-&gt;process( update_field_list =&gt; { foo =&gt; { default =&gt; 'my_foo' } } );
   $form-&gt;process( defaults =&gt; { foo =&gt; 'my_foo' }, params =&gt; $params );
</pre>
<p>For forms where you pass in an 'item' (usually a database row object), the values in that object will be used preferentially; if an accessor exists in the 'item' object, then the defaults won't be used. (If an accessor doesn't exist, the defaults *will* be used.)</p>

<pre>   $form-&gt;process( item =&gt; $row, params =&gt; {} );
</pre>
<p>For the above call the 'default' on the field will not be used, which is usually what you want.</p>
<p>When creating a new database record with your form, if you don't pass in an empty row, then the field defaults will be used, or you can provide defaults in an 'init_object'.</p>

<pre>   note: the form class has 'item_class' set already.
   $form-&gt;process( schema =&gt; $schema, init_object =&gt; $obj ... );
</pre>
<p>If you provide an empty row object for 'create' type actions, however, you might want some defaults filled in. This can be done by filling the values into the row object or by turning on the form flag 'use_defaults_over_obj'.</p>

<pre>   $form-&gt;process( item =&gt; $empty_row, use_defaults_over_obj =&gt; 1 );
</pre>
<p>If you always want new DBIC results to be ignored, you could set the flag in a base form method:</p>

<pre>    sub set_active {
        my $self = shift;
        $self-&gt;next::method;
        if ( $self-&gt;item and ! $self-&gt;item-&gt;in_storage ) {
            $self-&gt;use_defaults_over_obj(1);
        }
    }
</pre>
<p>You could also pass in another object or hashref in the 'init_object' attribute, and set the 'use_init_obj_over_item' flag:</p>

<pre>   $form-&gt;process( item =&gt; $empty_row, init_object =&gt; $example,
                   use_init_obj_over_item =&gt; 1 );
</pre>
<p>Note that the 'use_init_obj_over_item' and 'use_defaults_over_obj' flags are automatically cleared (if you're using persistent forms).</p>
<p>For forms where some defaults come from a database row, and some defaults come from some other dynamic source (so that putting them into the field definitions doesn't make sense), you can use the 'use_init_obj_when_no_accessor_in_item' flag to provide two different sets of defaults, one set in the 'item' (usually a db row) and one set in the init_obj. If the 'item' is undefined, the values in the init_object are used.</p>

<pre>    in form: has '+use_init_obj_when_no_accessor_in_item' =&gt; ( default =&gt; 1 );
    $form-&gt;process( item =&gt; $item, init_object =&gt; { foo =&gt; '...' }, .. );
</pre>
<p>There is a convenience method for setting 'defaults' on a number of fields at once, the form's 'defaults' attribute, which uses the same mechanism as 'update_field_list' but only sets defaults. Note that this hashref is structured like the update_field_list with regard to field names, while the 'init_object' uses &quot;structured&quot; data:</p>

<pre>   my $defaults = {
       model =&gt; 'standard',
       'opts.color' =&gt; 'Red',
       'opts.size'  =&gt; 'Big',
   };
   my $init_object =&gt; {
       model =&gt; 'standard',
       opts  =&gt; { color =&gt; 'Red', size =&gt; 'Big' }
   };
   $form-&gt;process( defaults =&gt; $defaults, ... );
   $form-&gt;process( init_object =&gt; $init_object ... );
</pre>
<p>In addition, the 'defaults' actually changes the 'default' stored in the field definitions, while the init_object does not.</p>
<p>There is also an alternative attribute in the fields, 'default_over_obj', but the new 'use_defaults_over_obj' and 'use_init_obj_over_item' flags, make it less necessary. Note that the 'default_over_obj' attribute only provides a default if an item/init_object and accessor exists.</p> <h3>Defaults when processing params</h3>
<p>Normally when a form is posted, the params will contain all the values that are necessary to fill in the form. However, when a form is used in an API-like fashion, such as complex search forms, sometimes it is convenient to only provide particular params and let the others use defaults. However when the results are built from input, fields with no input are skipped unless the field has a value for 'input_without_param'. There is an additional form-level flag, 'use_fields_for_input_without_param' which will cause fields with no param entry to be built from the fields. This means that 'defaults' on the field will be used to provide a value and an input for the field.</p> <h3>Query parameters for defaults</h3>
<p>You can use either the 'defaults' hashref or the 'init_object' to provide query parameter 'defaults'. They should not be provided in the 'params' hash, because then FormHandler will assume that the form has been posted and attempt to validate, which you don't want to do until the form has been submitted. Or you can use the 'posted' flag, to indicate whether or not to perform validation:</p>

<pre>    $form-&gt;process( posted =&gt; ( $c-&gt;req-&gt;method eq 'POST' ), params =&gt; $c-&gt;req-&gt;params );
</pre>
<p>Note that in Catalyst, there are 'query_parameters' and 'body_parameters'. The 'parameters' contains both 'query_parameters' and 'body_parameters'.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
