---
title: "HTML::FormFu::Constraint(3)"
name: "html-formfu-constraint"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint/"
description: "HTML::FormFu::Constraint – Constrain User Input"
---

<p>HTML::FormFu::Constraint – Constrain User Input</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    elements:
      - type: Text
        name: foo
        constraints:
          - type: Length
            min: 8
            when:
              field: bar
              values: [ 1, 3, 5 ]
      - type: Text
        name: bar
        constraints:
          - Integer
          - Required
    constraints:
      - SingleValue</code></pre><h2>DESCRIPTION</h2>
<p>User input is processed in the following order:</p>
<dl> 
<dt>Filters</dt> 
 
<dt>Constraints</dt> 
 
<dt>Inflators</dt> 
 
<dt>Validators</dt> 
 
<dt>Transformers</dt> 

</dl>
<p>See &quot;FORM LOGIC AND VALIDATION&quot; in HTML::FormFu for further details.</p>
<p>&quot;constraints&quot; in HTML::FormFu can be called on any form, block element (includes fieldsets) or field element.</p>
<p>If called on a field element, no &quot;name&quot; argument should be passed.</p>
<p>If called on a form or block element, if no &quot;name&quot; argument is provided, a new constraint is created for and added to every field on that form or block.</p>
<p>See &quot;FORM LOGIC AND VALIDATION&quot; in HTML::FormFu for further details.</p> <h2>METHODS</h2> <h3>type</h3>
<p>Returns the &quot;type&quot; argument originally used to create the constraint.</p> <h3>not</h3>
<p>If true, inverts the results of the constraint - such that input that would otherwise fail will pass, and vise-versa.</p>
<p>This value is ignored by some constraints - see the documentation for individual constraints for details.</p> <h3>only_on_reps</h3>
<p>Argument: \@repeatable_count</p>
<p>For constraints added to fields within a Repeatable element, if &quot;only_on_reps&quot; is set, the constraint will only be run for fields whose repeatable_count matches one of these set values.</p>
<p>Not available for the constraints listed in &quot;Unsupported Constraints&quot; in HTML::FormFu::Element::Repeatable.</p> <h3>message</h3>
<p>Arguments: $string</p>
<p>Set the message which will be displayed if the constraint fails.</p> <h3>message_xml</h3>
<p>Arguments: $string</p>
<p>Variant of &quot;message&quot; which ensures the value won't be XML-escaped.</p> <h3>message_loc</h3>
<p>Arguments: $string</p>
<p>Variant of &quot;message&quot; which uses localize to create the message.</p> <h3>localize_args</h3>
<p>Provide arguments that should be passed to localize to replace &quot;[_1]&quot;, &quot;[_2]&quot;, etc. in the localized string.</p> <h3>force_errors</h3>
<p>See &quot;force_errors&quot; in HTML::FormFu for details.</p> <h3>parent</h3>
<p>Returns the field object that the constraint is associated with.</p> <h3>form</h3>
<p>Returns the HTML::FormFu object that the constraint's field is attached to.</p> <h3>name</h3>
<p>Shorthand for &quot;$constraint-&gt;parent-&gt;name&quot;</p> <h3>when</h3>
<p>Defines a condition for the constraint. Only when the condition is fulfilled the constraint will be applied.</p>
<p>This method expects a hashref.</p>
<p>The &quot;field&quot; or &quot;callback&quot; must be supplied, all other fields are optional.</p>
<p>If &quot;value&quot; or &quot;values&quot; is not supplied, the constraint will pass if the named field's value is true.</p>
<p>The following keys are supported:</p>
<dl> 
<dt>field</dt> 
<dd>Nested-name of form field that shall be checked against - if &quot;when-&gt;{value}&quot; is set, the &quot;when&quot; condition passes if the named field's value matches that, otherwise the &quot;when&quot; condition passes if the named field's value is true.</dd> 
<dt>fields</dt> 
<dd>Array-ref of nested-names that shall be checked. The &quot;when&quot; condition passes if all named-fields' values pass, using the same rules as &quot;field&quot; above.</dd> 
<dt>any_field</dt> 
<dd>Array-ref of nested-names that shall be checked. The &quot;when&quot; condition passes if any named-fields' values pass, using the same rules as &quot;field&quot; above.</dd> 
<dt>value</dt> 
<dd>Expected value in the form field 'field'</dd> 
<dt>values</dt> 
<dd>Array of multiple values, one must match to fulfill the condition</dd> 
<dt>not</dt> 
<dd>Inverts the when condition - value(s) must not match</dd> 
<dt>callback</dt> 
<dd>A callback subroutine-reference or fully resolved subroutine name can be supplied to perform complex checks. An hashref of all parameters is passed to the callback sub. In this case all other keys are ignored, including &quot;not&quot;. You need to return a true value for the constraint to be applied or a false value to not apply it. <p>The callback subroutine receives 2 arguments:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>$params (hashref of all submitted parameters)</dd> 
<dt>2.</dt> 
<dd>$constraint (the Constraint object)</dd>
</dl>  <h2>EXPERIMENTAL METHODS</h2> <h3>fetch_error_message</h3>
<p>Return value: $string</p>
<p>Attempt to return the error message that would be used if this constraint generated an error.</p>
<p>This will generally be correct for simple constraints with a fixed message or which use a placeholder from a known value, such as &quot;min&quot; in HTML::FormFu::Constraint::Min. This will generally &quot;not&quot; return the correct message for constraints which use &quot;others&quot; in HTML::FormFu::Role::Constraint::Others, where the field with an error is not known without actually fully processing a form submission.</p> <h2>CORE CONSTRAINTS</h2>
<dl> 
<dt>HTML::FormFu::Constraint::AllOrNone</dt> 
 
<dt>HTML::FormFu::Constraint::ASCII</dt> 
 
<dt>HTML::FormFu::Constraint::AutoSet</dt> 
 
<dt>HTML::FormFu::Constraint::Bool</dt> 
 
<dt>HTML::FormFu::Constraint::Callback</dt> 
 
<dt>HTML::FormFu::Constraint::CallbackOnce</dt> 
 
<dt>HTML::FormFu::Constraint::DateTime</dt> 
 
<dt>HTML::FormFu::Constraint::DependOn</dt> 
 
<dt>HTML::FormFu::Constraint::Email</dt> 
 
<dt>HTML::FormFu::Constraint::Equal</dt> 
 
<dt>HTML::FormFu::Constraint::File</dt> 
 
<dt>HTML::FormFu::Constraint::File::MIME</dt> 
 
<dt>HTML::FormFu::Constraint::File::MaxSize</dt> 
 
<dt>HTML::FormFu::Constraint::File::MinSize</dt> 
 
<dt>HTML::FormFu::Constraint::File::Size</dt> 
 
<dt>HTML::FormFu::Constraint::Integer</dt> 
 
<dt>HTML::FormFu::Constraint::JSON</dt> 
 
<dt>HTML::FormFu::Constraint::Length</dt> 
 
<dt>HTML::FormFu::Constraint::MaxLength</dt> 
 
<dt>HTML::FormFu::Constraint::MaxRange</dt> 
 
<dt>HTML::FormFu::Constraint::MinLength</dt> 
 
<dt>HTML::FormFu::Constraint::MinRange</dt> 
 
<dt>HTML::FormFu::Constraint::MinMaxFields</dt> 
 
<dt>HTML::FormFu::Constraint::Number</dt> 
 
<dt>HTML::FormFu::Constraint::Printable</dt> 
 
<dt>HTML::FormFu::Constraint::Range</dt> 
 
<dt>HTML::FormFu::Constraint::Regex</dt> 
 
<dt>HTML::FormFu::Constraint::Required</dt> 
 
<dt>HTML::FormFu::Constraint::Set</dt> 
 
<dt>HTML::FormFu::Constraint::SingleValue</dt> 
 
<dt>HTML::FormFu::Constraint::Word</dt> 

</dl> <h2>NON-CORE CONSTRAINTS AVAILABLE ON CPAN</h2>
<dl> 
<dt>HTML::FormFu::Constraint::reCAPTCHA</dt> 

</dl> <h2>CAVEATS</h2>
<p>See &quot;Unsupported Constraints&quot; in HTML::FormFu::Element::Repeatable for a list of constraints that won't work within HTML::FormFu::Element::Repeatable.</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p>
<p>Based on the original source code of HTML::Widget::Constraint, by Sebastian Riedel, &quot;sri@oook.de&quot;.</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
