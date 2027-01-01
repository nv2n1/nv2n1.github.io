---
title: "HTML::FormHandler::Manual::Intro(3)"
name: "html-formhandler-manual-intro"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-intro/"
description: "HTML::FormHandler::Manual::Intro – introduction to using FormHandler"
---

<p>HTML::FormHandler::Manual::Intro – introduction to using FormHandler</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>HTML::FormHandler is a form handling package that validates HTML form data and, for database forms, saves it to the database on validation. It has field classes that match various data types and HTML form elements, and rendering roles that can be used to render forms in many different ways, from hand-built forms to totally automated rendering. It can, of course, be used to validate data even if you are not interested in the rendering capabilities.</p><p>A FormHandler 'form' is a Perl subclass of HTML::FormHandler for non-database forms, or a subclass of HTML::FormHandler::Model::DBIC for database forms, and in it you define your fields and validation routines. Because it's a Perl class written in Moose, you have a lot of flexibility and control.</p><p>You can validate with Perl methods or Moose type constraints; you can use your own validation libraries. You can define your own field classes that perform specialized validation.</p><p>When the form is validated, you can get the validated values back with "$form-&gt;value".</p><p>A working example of a Catalyst app using FormHandler forms is available on github at &lt;https://github.com/gshank/formhandler-example&gt;.</p><h2>Basics</h2> <h3>Create a form class</h3>
<p>The most common way of using FormHandler is to create a form package. You must 'use' &quot;HTML::FormHandler::Moose&quot; and 'extend' FormHandler:</p>

<pre>    package MyApp::Form::Sample;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
</pre>
<p>Then you add some fields with 'has_field', and a field 'type' (the short name of the field package). (Fields with no type have type 'Text'.)</p>

<pre>    has_field 'foo';
    has_field 'bar' =&gt; ( type =&gt; 'Select' );
</pre>
<p>Basic field types are Text, Select, Checkbox, Submit, Hidden, Reset, TextArea, Password, Upload. See HTML::FormHandler::Manual::Fields for more information.</p> <h3>Or create a form class dynamically</h3>
<p>You can also create a form class 'dynamically', by creating a 'new' HTML::FormHandler object. Use a 'field_list' parameter to create the fields instead of 'has_field'.</p>

<pre>    my $form = HTML::FormHandler-&gt;new( field_list =&gt; [
            'username' =&gt; { type =&gt; 'Text' },
            'selections' =&gt; { type =&gt; 'Select' },
        ]
    );
</pre>
<p>Some features will not be available using this method (like the automatic use of 'validate_&lt;field_name&gt;' methods) and it's not as easy to test, of course.</p> <h3>Process the form</h3>
<p>The form's 'process' method should be run on each request, passing in the request parameters:</p>

<pre>    $form-&gt;process( params =&gt; $c-&gt;request-&gt;body_parameters,
        action =&gt; $action,
    );
</pre>
<p>If the parameters are not empty, then validation will be performed. The corollary is that you should not pass in extra parameters when the form has not been posted. A special 'posted' flag can be used if the form consists entirely of fields like checkboxes that do not include names in params if unchecked, and also works to prevent validation from being performed if there are extra params:</p>

<pre>    $form-&gt;process( posted =&gt; ( $c-&gt;req-&gt;method eq 'POST' ),
        params =&gt; $c-&gt;request-&gt;parameters, action =&gt; $action );
</pre>
<p>There is an alternative method for processing the form, which is sometimes preferred for persistent forms. It returns a 'result' object, and clears the form:</p>

<pre>    my $result = $form-&gt;run( params =&gt; $c-&gt;request-&gt;body_parameters );
</pre>
<p>You can also set most other FormHandler attributes on the 'process' call., One useful feature is that you can activate or inactivate fields:</p>

<pre>    $form-&gt;process( params =&gt; $params, active =&gt; ['field1', 'field2'] );
</pre>
<p>See also HTML::FormHandler.</p> <h3>Or process a database form</h3>
<p>A database form inherits from HTML::FormHandler::Model::DBIC instead of HTML::FormHandler. You must either pass in the DBIC row object or give FormHandler information to retrieve the row object.</p>

<pre>    $form-&gt;process( item =&gt; $row, params =&gt; $params );
    -- or --
    $form-&gt;process( item_id =&gt; $id, schema =&gt; $schema,
        item_class =&gt; 'MyRow', params =&gt; $params );
</pre>
<p>'item_class' is often set in the form class.</p>
<p>See also HTML::FormHandler::Manual::Database and HTML::FormHandler::TraitFor::Model::DBIC.</p> <h3>After processing the form</h3>
<p>A database form will have saved the data or created a new row, so often no more processing is necessary. You can get the structured field values from &quot;$form-&gt;value&quot;, and do whatever you want with them.</p>
<p>If the validation succeeded, you may want to redirect:</p>

<pre>    $form-&gt;process( params =&gt; $params );
    return unless $form-&gt;validated
    $c-&gt;res-&gt;redirect( .... );
    -- or --
    return unless $form-&gt;process( params =&gt; params );
    $c-&gt;res-&gt;redirect;
</pre> <h3>Rendering the form</h3>
<p>At its simplest, all you need to do is &quot;$form-&gt;render&quot; in a template.</p>

<pre>    [% form.render %]
</pre>
<p>The automatic rendering is powerful and flexible -- you can do almost anything with the right settings. Or you can render the form with a template.</p>
<p>The form object will give you a hashref of values suitable for filling in the form with &quot;$form-&gt;fif&quot;.</p>
<p>By default FormHandler structures fields (and renders them) in a way that matches the database. If you want to organize the rendering output in different ways, you can use blocks to organize your fields.</p>

<pre>   has_block 'fieldset1' =&gt; ( render_list =&gt; ['foo', 'bar'] );
</pre>
<p>For more rendering info, see HTML::FormHandler::Manual::Rendering.</p> <h3>Defaults for form fields</h3>
<p>The simplest way to provide defaults is by setting the default attribute in a field definition:</p>

<pre>   has_field 'my_foo' =&gt; ( default =&gt; 'my_foo' );
</pre>
<p>The database row ('item') that is passed in will provide initial values for the form, of course. You can also provide default values with an 'init_object', which acts kind of like a database object:</p>

<pre>   $form-&gt;process( init_object =&gt; { foo =&gt; '...', bar =&gt; '...' } );
</pre>
<p>There are a number of other flags and methods for providing defaults. See HTML::FormHandler::Manual::Defaults.</p> <h3>Validation</h3>
<p>You can validate a field with a method in the form 'validate_&lt;field_name&gt;':</p>

<pre>    has_field 'foo';
    sub validate_foo {
        my ( $self, $field ) = @_; # self is the form
        unless( $field-&gt;value == .... ) {
            $field-&gt;add_error( .... );
        }
    }
</pre>
<p>You can provide a validation coderef that will be a field method:</p>

<pre>    has_field 'foo' =&gt; ( validate_method =&gt; \&amp;check_foo );
    sub check_foo {
        my $self = shift; # self is field
        unless( $self-&gt;value == ... ) {
            $self-&gt;add_error( ... );
        }
    }
</pre>
<p>You can use 'apply' to use Moose types for validation, from HTML::FormHandler::Types or another Moose type collection:</p>

<pre>    use HTML::FormHandler::Types ('NotAllDigits');
    ...
    has_field 'my_field' =&gt; ( apply =&gt; [NotAllDigits] );
</pre>
<p>Or create validators with check:</p>

<pre>    has_field 'quux' =&gt; (
        apply =&gt; [ { check =&gt; qr/abc/, message =&gt; 'Not a valid quux' } ] );
</pre>
<p>You can also create custom fields with custom validation, or use an existing field that does the validation you need.</p>
<p>See HTML::FormHandler::Manual::Validation for more information on validation or HTML::FormHandler::Manual::Fields for more information on fields.</p> <h3>Organizing your form code</h3>
<p>You can use 'has_field' and 'has_block' in Moose roles:</p>

<pre>    package MyApp::Form::Role::Address;
    use HTML::FormHandler::Moose::Role;
    has_field 'foo';
    has_block 'bar';
</pre>
<p>Your forms can inherit from base classes that set common application defaults. You can override field definitions with '+'.</p>
<p>You can create 'compound' fields and include them in a form:</p>

<pre>    package MyApp::Form::Field::Complex;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler::Field::Compound';
    has_field 'field1' =&gt; ( validate_method =&gt; \&amp;validate_field1 );
    has_field 'field2' =&gt; ( type =&gt; 'Select',
        options_method =&gt; \&amp;options_field2 );
    sub validate_field1 { ... }
    sub options_field2 { ... }
    ...
    package MyApp::Form::Complex;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
    has '+field_name_space' =&gt; ( default =&gt; 'MyApp::Form::Field' );
    has_field 'compound1' =&gt; ( type =&gt; 'Complex' );
    has_field 'compound2' =&gt; ( type =&gt; 'Complex' );
</pre> <h3>Testing</h3>
<p>It's much easier to write unit tests for FormHandler forms than for Catalyst controllers. The 't' directory of the downloaded distribution has lots of examples. See HTML::FormHandler::Manual::Testing for more information.</p> <h2>Localization</h2>
<p>FormHandler's built-in errors are added to the form fields with &quot;$field-&gt;add_error&quot;, and to the form with &quot;$form-&gt;add_form_error&quot;. These methods call a &quot;$self-&gt;_localize&quot; method which is a coderef set from the field's default_localize sub, the field's 'localize_meth' attribute with &quot;localize_meth =&gt; sub {}&quot;, or a form's sub localize_meth. The default localize uses Locale::Maketext. You can also use duck_type classes for localization. See the documentation in HTML::FormHandler::TraitFor::I18N and the tests in xt/locale.t.</p>
<p>If you wish to skip localization for a particular message (such as for system errors) you can use &quot;$field-&gt;push_errors&quot; or &quot;$form-&gt;push_form_errors&quot;.</p>
<p>See also HTML::FormHandler::TraitFor::I18N.</p> <h2>Performance</h2>
<p>FormHandler makes heavy use of Moose, so almost all of FormHandler's profiled time will actually be in Moose methods, mostly constructing form and field attributes. Some people prefer to use a persistent form class (in a Moose attribute) in order to skip the form building step on each call. Other people don't like that solution because state will remain in the form until the next process call. The 'clear' method is called at the beginning of each 'process', but additional Moose attributes in the form, etc, will have to cleared by the programmer.</p>
<p>If you are loading options from the database and you don't need to have them refreshed each time, you can set the 'do_not_reload' flag in the Select/Multiple field. If you're not using the field widget roles, you can set the 'no_widgets' flag. If you always use 'process' on each call (recommended) then you can set the 'no_preload' flag in the form to skip building results in BUILD (new).</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
