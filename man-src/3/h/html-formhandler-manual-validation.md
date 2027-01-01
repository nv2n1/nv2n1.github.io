---
title: "HTML::FormHandler::Manual::Validation(3)"
name: "html-formhandler-manual-validation"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-validation/"
description: "HTML::FormHandler::Manual::Validation – validating fields"
---

<p>HTML::FormHandler::Manual::Validation – validating fields</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>There are many options for validating fields in FormHandler. Some validation is from field attributes, some from form or field methods, some from 'apply' actions on the fields.</p><h2>Field attributes for validation</h2>
<p>Each individual field may have additional attributes that relate to validation, which are not documented here. See the individual field documentation, linked from HTML::FormHandler::Manual::Fields.</p> <h3>required, required_when</h3>
<p>Setting the 'required' flag on a field initiates a check for the existence of some value. If the field does not have a value, the 'required' error message is issued.</p>

<pre>   has_field 'section' =&gt; ( required =&gt; 1,
       messages =&gt; { required =&gt; 'Please provide a section' } );
</pre>
<p>Note that a required flag on a subfield -- a field inside a compound field or repeatable field -- does not cause the containing field to be required. You need to set 'required' all the way up, if that's the behavior that you want.</p>
<p>If a field is empty and *not* required, no other field validation will be performed unless the 'validate_when_empty' flag (see below) is set. The form's 'validate' method, however, will always be called.</p>
<p>There is also the 'required_when' attribute, which works the same way as the 'when' key on the apply actions.</p>

<pre>    has_field 'fee' =&gt; ( required_when =&gt; { 'fie' =&gt; 2 } );
</pre>
<p>When a 'required' or 'required_when' check fails, a 'missing' flag is set in the result:</p>

<pre>    if ( $field-&gt;missing ) { ... }
</pre> <h3>range_start, range_end</h3>
<p>Starting and ending range for number fields.</p> <h3>unique</h3>
<p>Attribute used by the DBIC model to check for uniqueness.</p> <h3>validate_when_empty</h3>
<p>If its 'validate_when_empty' flag is set to a true value, then a field will always undergo validation when its form is processed, even when that field is empty.</p> <h2>Validation methods</h2> <h3>validate_method</h3>
<p>You can provide a validation method for a field by setting a coderef with 'validate_method'.</p>

<pre>    has_field 'fox' =&gt; ( validate_method =&gt; \&amp;check_fox );
    sub check_fox {
        my $self = shift; # self is the fox field
        unless( $self-&gt;value eq .... ) {
            $self-&gt;add_error('....');
        }
    }
</pre> <h3>validate_&lt;field_name&gt;</h3>
<p>If you provide a 'validate_&lt;field_name&gt;' method it will be automatically used.</p>

<pre>    has_field 'cat';
    sub validate_cat {
        my ( $self, $field ) = @_; # self is the form
        unless ( $field-&gt;value eq  ... ) {
            $field-&gt;add_error( '...' );
        }
    }
</pre>
<p>If the field name has periods in it, they should be replaced with underscores.</p> <h3>form validate method</h3>
<p>A form validation method can be used to do cross-validation or validation checks that need information from more than one field.</p>

<pre>    sub validate {
        my $self = shift;
        $self-&gt;field('foo')-&gt;add_error('....')
            if( $self-&gt;field('foo')-&gt;value eq '..' &amp;&amp;
                    $self-&gt;field('bar')-&gt;value eq '..' );
    }
</pre> <h3>field validate method</h3>
<p>You can create a custom field to contain a commonly used validation. The validation in a custom field can be done with 'apply' or by using a 'validate' method.</p>

<pre>    package MyApp::Form::Field::Custom;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler::Field'; # or a subclass of Field
    sub validate {
        ....
    }
</pre> <h2>Apply Actions: Filters, transformations, and constraints</h2>
<p>The actions in the 'apply' array (stored in the 'actions' attribute) will be performed in the order they are specified, allowing fine-grained control over inflation and validation. You can check constraints after transformations and vice versa. You can weave all three types of actions in any order you need.</p>
<p>The two valid 'apply' array elements are 1) Moose types and 2) hashrefs with one of three keys: 'check', 'transform', and 'type'. The hashrefs will usually also have an additional key, 'message', with a string, array or coderef providing an error message, which is localized.</p>
<p>The 'check' key can point to a regex, arrayref of strings, or coderef. The value of the 'transform' key should be a coderef. The value of the 'type' key is a Moose type.</p>
<p>In addition to the check and type keys, you can provide a 'when' key to only perform this validation when a particular field is a particular value:</p>

<pre>    has_field 'fee';
    has_field 'fie' =&gt; ( apply =&gt; [
        { when =&gt; { fee =&gt; 1 }, check =&gt; qr/when/, message =&gt; 'Wrong fie' },
    ]);
    has_field 'fo';
    has_field 'fum_comp' =&gt; ( type =&gt; 'Compound' );
    has_field 'fum_comp.one';
    has_field 'fum_comp.two' =&gt; ( apply =&gt; [
        { when =&gt; { '+fee' =&gt; [1,2,3] }, check =&gt; qr/when/, message =&gt; 'Wrong two' },
    ]);
</pre>
<p>The field name key in the 'when' hashref is assumed to be a field at the same &quot;level&quot; as this field (i.e. a sibling field in a compound). If you want to specify a field name from the form, prepend the name with a '+'.</p>
<p>The 'when' hashref can contain multiple key/value pairs. This simply extends its test across multiple fields; all fields named in the hashref's keys must match their respective values in order for the overall 'when' test to pass.</p>

<pre>     when =&gt; { foo =&gt; 3 }        # when the foo field value is 3
     when =&gt; { foo =&gt; [1,2,3]}   # when foo is 1, 2, or 3
     when =&gt; { foo =&gt; sub { $_[0] &gt; 0 }}  # when foo is greater than 0
     when =&gt; { foo =&gt; sub { $_[0] ne ''}} # when foo is the empty string
</pre>
<p>Transformations and coercions are called in an eval to catch the errors. Warnings are trapped in a sigwarn handler.</p>
<p>If the conditions get too complicated to easily fit into a when condition, you can always create a validation method instead.</p>
<p>See also HTML::FormHandler::Field and HTML::FormHandler::Validate. See HTML::FormHandler::Manual::InflationDeflation for information on inflation and deflation.</p> <h3>Moose types</h3>
<p>Moose types can be used to do both constraints and transformations. If a coercion exists it will be applied, resulting in a transformation. After coercing, the result is checked. You can use type constraints from MooseX::Types libraries or defined using Moose::Util::TypeConstraints.</p>
<p>FormHandler supplies a library of Moose types in HTML::FormHandler::Types.</p>

<pre>    use HTML::FormHandler::Types ('NotAllDigits');
    has_field 'foo' =&gt; ( apply =&gt; [ NotAllDigits ] );
</pre>
<p>You can create your own library of types, too. Or you can create a type constraint in the form:</p>

<pre>  use Moose::Util::TypeConstraints;
  subtype 'GreaterThan10'
     =&gt; as 'Int'
     =&gt; where { $_ &gt; 10 }
     =&gt; message { &quot;This number ($_) is not greater than 10&quot; };
  has_field 'text_gt' =&gt; ( apply=&gt; [ 'GreaterThan10' ] );
</pre>
<p>Moose types can also be used for their coercions to do transformations.</p>

<pre>  subtype 'MyInt'
      =&gt; as 'Int';
  coerce 'MyInt'
      =&gt; from 'MyStr'
      =&gt; via { return $1 if /(\d+)/ };
</pre>
<p>You can also use the 'type' keyword with a Moose type if you want to change the message:</p>

<pre>    has_field 'text_gt' =&gt; ( apply =&gt; [
        { type =&gt; 'GreaterThan10',
          message =&gt; 'Number is too small' } ] );
</pre> <h3>transform</h3>
<p>A 'transform' changes the format of a field's value, and does not need a message. It takes a coderef.</p>

<pre>   has_field 'another_field' =&gt; (
      apply =&gt; [ { transform =&gt; sub{ sprintf '&lt;%.1g&gt;', $_[0] } } ]
   );
</pre>
<p>Note that transformed values are not displayed in the HTML form unless the 'fif_from_value' flag is set. The transformed values are saved to the database or returned in &quot;$form-&gt;value&quot;.</p> <h3>'check' regex</h3>
<p>Checks that field value matches the regex.</p>

<pre>   has_field 'some_field' =&gt; (
      apply =&gt; [ { check =&gt; qr/aaa/, message =&gt; 'Must contain aaa' } ],
   );
</pre>
<p>You can use regex libraries like Regexp::Common too:</p>

<pre>    use Regexp::Common ('URI');
    ...
    has_field 'my_url' =&gt; ( apply =&gt; [
        { check =&gt; qr/$RE{URI}{HTTP}/,
           message =&gt; 'Invalid URL' } ] );
</pre> <h3>'check' arrayref (matches)</h3>
<p>Provide an arrayref of strings to match against.</p>

<pre>   has_field 'set_error' =&gt; (
      apply =&gt; [
         { check   =&gt; [ 'abc', 'bbb' ],
            message =&gt; 'Must be &quot;aaa&quot; or &quot;bbb&quot;' }
      ]
   );
</pre> <h3>'check' coderef</h3>
<p>Provide a validation function to check. A 'check' coderef will be passed the current value of the field and should return true or false. Note that the field is passed in as the second argument, to allow simple functions to work properly.</p>

<pre>   has_field 'callback_pass' =&gt; (
      apply =&gt; [
         { check =&gt; \&amp;check_callback_pass,
             message =&gt; 'Must contain number greater than 10', }
       ]
   );
   sub check_callback_pass {
       my ( $value, $field ) = @_;
       if( $value =~ /(\d+)/ ) {
           return $1 &gt; 10;
       }
   }
</pre> <h3>message</h3>
<p>The message for the above checks can also be an arrayref or coderef. The arrayref is useful for localized messages. You can also provide error messages for Moose types.</p>

<pre>   has_field 'message_sub' =&gt; (
      apply =&gt; [
         { check   =&gt; [ 'abc' ],
            message =&gt; \&amp;err_message }
      ]
   );
   sub err_message {
       my ($value, $field ) = @_;
       return $field-&gt;name . ': Must be &quot;abc&quot;';
   }
   has_field 'message_arrayref' =&gt; (
      apply =&gt; [ { check =&gt; qr/aaa/,
          message =&gt; ['Must contain [_1]', 'aaa'] } ],
   );
   has_field 'my_moose_type_field' =&gt; (
      apply =&gt; [ { type =&gt; SomeType,
         message =&gt; 'Invalid ...' } ] );
</pre> <h3>actions in a field class</h3>
<p>To declare actions inside a field class use HTML::FormHandler::Moose and 'apply' sugar:</p>

<pre>   package MyApp::Field::Test;
   use HTML::FormHandler::Moose;
   extends 'HTML::FormHandler::Field;
   apply [ 'SomeConstraint', { check =&gt; ..., message =&gt; .... } ];
   1;
</pre>
<p>Actions specified with apply are cumulative. Actions may be specified in field classes and additional actions added in the 'has_field' declaration.</p>
<p>You can see examples of field classes with 'apply' actions in the source for HTML::FormHandler::Field::Money and HTML::FormHandler::Field::Email, and in t/constraints.t.</p> <h2>Dependency</h2>
<p>The 'dependency' attribute is an array of arrays of field names. During validation, if any field in a given group has a value that matches the pattern /\S/ (non-blank), the 'required' flag is set for all of the fields in the group.</p>

<pre>   has '+dependency' =&gt; ( default =&gt; sub {
            [
               ['address', 'city', 'state', 'zip'],
               ['cc_no', 'cc_expires'],
            ],
        },
    );
</pre>
<p>You can also use the 'required_when' flag to do something similar.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
