---
title: "HTML::FormHandler::Manual::Errors(3)"
name: "html-formhandler-manual-errors"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-errors/"
description: "HTML::FormHandler::Manual::Errors – FormHandler error methods"
---

<p>HTML::FormHandler::Manual::Errors – FormHandler error methods</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>Errors and error messages for HTML::FormHandler.</p><h2>DESCRIPTION</h2>
<p>Errors are added to field or form objects by the field 'add_error' method or the form 'add_form_error' method. FormHandler will perform the 'add_error' for you for built-in validation or 'apply' actions. When performing your own validation in a validation method, you must do the 'add_error' yourself.</p>
<p>Errors, along with 'input' and 'value' attributes, are collected in the FormHandler 'result' objects. A number of error retrieving methods are delegated to the field and form classes.</p>
<p>The existence (or not) of errors determines whether or not the form has been 'validated'.</p> <h2>Form methods</h2>
<dl> 
<dt>errors</dt> 
<dd>Returns an array of localized error strings (both field and form errors):  <pre>    my @errors = $form-&gt;errors;
    </pre> <p>Note: this is a form method, not a result method. For the same thing from a result object, use &quot;$result-&gt;form_and_field_errors&quot;.</p> </dd> 
<dt>has_errors</dt> 
<dd>Both 'form' errors and errors from the tree of subfields  <pre>    if( $form-&gt;has_errors ) {
        &lt;do something&gt;
    }
    </pre> </dd> 
<dt>form_errors, all_form_errors</dt> 
<dd>Returns an arrayref / array of error strings on the form (not including field errors).  <pre>    foreach my $err ( $self-&gt;all_form_errors ) {
        $output .= &quot;&lt;span class=&quot;error&quot;&gt;$err&lt;/span&gt;&quot;;
    }
    </pre> </dd> 
<dt>has_form_errors</dt> 
<dd>Does the form have form_errors?</dd> 
<dt>add_form_error</dt> 
<dd>Add an error to the form which is not associated with a specific field.  <pre>    sub validate {
        my $self = shift;
        unless( &lt;some condition&gt; ) {
            $self-&gt;add_form_error('....');
        }
    }
    </pre> </dd> 
<dt>push_form_errors</dt> 
<dd>Add a non-localized error to the form.</dd>
</dl> <h2>Field methods</h2>
<p>The most common error method is probably 'add_error', which you use in the validation process.</p>

<pre>    sub validate_foo {
        my ( $self, $field ) = @_;
        unless ( &lt;some_condition&gt; ) {
            $field-&gt;add_error('Error condition');
        }
    }
</pre>
<dl> 
<dt>errors</dt> 
<dd>Returns an array of error strings.</dd> 
<dt>has_errors</dt> 
<dd>Does the field have errors? Note that a compound field that contains subfields with errors will not return true for this method. If you want to know if there are errors in the subfields, do 'has_error_fields'.</dd> 
<dt>num_errors</dt> 
 
<dt>add_error</dt> 
<dd>Add an error to the field. Localization is performed.</dd> 
<dt>push_errors</dt> 
<dd>Add an error without localization.</dd> 
<dt>error_fields</dt> 
<dd>In a compound field (and its subclasses, like 'Repeatable'), the list of fields with errors.</dd>
</dl> <h2>Result methods</h2>
<p>The input, value, and error attributes are actually stored in the result objects. Although most of the methods are delegated to the form and field classes, there are times, such as when rendering (because you might be rendering a result that's been peeled off of the form object), that you may need to use result methods.</p>
<p>These are the main methods that you might need to use.</p>
<dl> 
<dt>has_errors</dt> 
 
<dt>errors</dt> 
 
<dt>error_results</dt> 
<dd>The results with errors; 'error_fields' is a wrapper around this.</dd>
</dl> <h2>Messages</h2>
<p>The base field class and the field subclasses have some 'built-in' error messages. These can be modified by setting the 'messages' hashref in the form or the individual fields.</p>
<p>When a message is retrieved in a field with &quot;$field-&gt;get_message('upload_file_')&quot; for example, the 'get_message' method will look first in user-set field specific messages, then in user-supplied form messages, finally in messages provided by the field classes.</p>

<pre>   package MyApp::Form;
   use HTML::FormHandler::Moose;
   extends 'HTML::FormHandler';
   sub build_messages {
       return { required =&gt; '....', my_message =&gt; '....' };
   }
   ...
   my $form = MyApp::Form-&gt;new( messages =&gt; { required =&gt; '...', ...} );
   ...
   has_field 'my_field' =&gt; ( messages =&gt; { required =&gt; 'Please provide a my_field' },
       required =&gt; 1 );
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
