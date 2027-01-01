---
title: "HTML::FormHandler::Manual::Fields(3)"
name: "html-formhandler-manual-fields"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-fields/"
description: "HTML::FormHandler::Manual::Fields – brief documentation of available fields"
---

<p>HTML::FormHandler::Manual::Fields – brief documentation of available fields</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>See also HTML::FormHandler::Field for a description of the base field attributes.</p><p>The inheritance hierarchy of HTML::FormHandler Fields</p><pre><code>   Text
      Money
      Password
      Hidden
      Integer
         PosInteger
      Float
      Date
         DateMDY
      Email
      TextCSV
   TextArea
   Select
      Multiple
      SelectCSV
      BoolSelect
      IntRange
         Hour
         Minute
         MonthDay
         Month
         Second
         Year
      MonthName
      Weekday
   Checkbox
      Boolean
   Compound
      Repeatable
      Duration
      DateTime
   NoValue
      Submit
      Reset
      Button
      Display
      AddElement
      RmElement
      NonEditable
   PrimaryKey
   Upload
   File</code></pre><h2>DESCRIPTION</h2>
<p>A form's fields are created from the 'has_field' and 'field_list' definitions. FormHandler processes the field lists and creates an array of HTML::FormHandler::Field objects. The &quot;type&quot; of a field determines which field class to use. The field class determines which attributes are valid for a particular field. A number of field classes are provided by FormHandler. You can customize the validation in your form on a per field basis, but validation that will be used for more than one field might be more easily handled in a custom field class.</p>
<p>Fields are accessed with &quot;form-&gt;field('name')&quot;. Field errors are in &quot;$field-&gt;errors&quot;.</p>
<p>If the 'field_name_space' is not set, fields will be loaded from the HTML::FormHandler::Field name space. If you provide a 'field_name_space' it will be searched before FormHandler. If you want to explicitly list the field's package, prefix it with a plus sign. The field_name_space plus the default name spaces 'HTML::FormHandler::Field' and 'HTML::FormHandlerX::Field' will be searched for fields.</p>

<pre>    has '+field_name_space' =&gt; ( default =&gt; 'MyApp::Form::Field' );
    has_field 'name' =&gt; ( type =&gt; 'Text' ); # HTML::FormHandler::Field::Text
    has_field 'name' =&gt; ( type =&gt; '+My::FieldType' ); # My::Fieldtype
    has_field 'foo'  =&gt; ( type =&gt; '+Foo' );  # MyApp::Form::Field::Foo
      or
    has_field 'foo'  =&gt; ( type =&gt; 'Foo' );  # MyApp::Form::Field::Foo
</pre>
<p>The most basic type is &quot;Text&quot;, which is usually a 'text' HTML element and a string data type. (If the type of a field is not specified, it will be set to 'Text'.) A &quot;Select&quot; field type is a HTML select element, and validates against the list of values provided in the 'options'. A &quot;Multiple&quot; type is like &quot;Select&quot; but it allows selecting more than one value at a time.</p>
<p>Many field classes contain only a list of constraints and transformations to apply. Some use the 'validate' method, which is called after the actions are applied. Some build a custom select list using 'build_options'.</p>
<p>There are two rough categories of Field classes: those that do extra processing and those that are simple validators. The 'Compound', 'Repeatable', and 'Select' fields are fields that are functional.</p> <h2>Field names</h2>
<p>The standard way to use FormHandler is with field names that match your database accessors. If you want to prepend the HTML field names with a name plus dot, you can set the form 'name' and use the 'html_prefix' flag. &quot;$name.&quot; will be stripped from the beginning of the HTML fields before processing by HFH, and will be added back in 'fif'. The field's 'html_name' convenience attribute will return this name for use in templates.</p>
<p>If you want the FormHandler field name to be different than the database accessor, set 'accessor' on your fields. (It defaults to the field name.) You could then use any name that you want for your field.</p>
<p>There are a number of name-related field attributes. The 'name' is the name used to identify this particular field in this fields array. The 'full_name' includes the names of all parents of this field, like 'address.street.streetname'. The 'html_name' is the same as the 'full_name' unless you have set the 'html_prefix' flag, in which case it includes the form name: 'myform.address.street.streetname'.</p>
<p>To retrieve a field by name, you can use either the full_name or a chain: &quot;$form-&gt;field('address')-&gt;field('street')-&gt;field('streetname')&quot; or: &quot;$form-&gt;field('address.street.streetname')&quot;.</p> <h2>Creating custom fields</h2>
<p>Subclass a custom field from HTML::FormHandler::Field, or one of the existing subclasses. Almost everything that is done in a custom field class can also be done in a form. The advantage of a field class is that it can simplify declaration of often-repeated sets of attributes.</p>
<p>The simplest subclasses contain only a 'validate' routine or an 'apply' attribute, which is called by the base Field class from 'process'. Look at HTML::FormHandler::Field::Email, for example.</p>
<p>If the field's value will be an object instead of a simple scalar, such as a DateTime, and you want to use the transformed value to fill in the form, then you will also need a deflation or field class 'deflate' method to reformat the object into a form suitable for an HTML form field. See HTML::FormHandler::Manual::InflationDeflation for more info.</p>
<p>Some custom fields might only require setting certain attributes to defaults, such as the HTML::FormHandler::Field::Hour field, which set 'range_start' to 0 and 'range_end' to 23. A 'select' field might override the 'build_options' builder for the 'options' array, like HTML::FormHandler::Field::IntRange. A field may add additional attributes, such as 'label_format' in HTML::FormHandler::Field::IntRange, or set the 'required' message.</p>
<p>An alternative to new field classes for many field validations might be roles with collections of validations.</p> <h2>Other field packages</h2>
<p>Some custom fields are supplied as CPAN packages, in the HTML::FormHandlerX name space.</p>
<p>reCAPTCHA</p>
<p>DateTimeNatural</p>
<p>URI::HTTP</p> <h2>Fields supplied by FormHandler</h2> <h3>Basic Fields</h3>
<p>Although there are a lot of fields provided (probably too many) a lot of them are &quot;convenience&quot; fields or &quot;name&quot; fields, where the main benefit is that the field type is a name that gives the main purpose of the field. Most of these fields could be replaced by a basic field with a bit of validation or some select options. A few of the fields are special purpose fields that won't be used very often.</p>
<p>The fields in this section are the basic fields, the commonly used fields that will be most often used in a form.</p>
<p><i>Text</i></p>
<p>A string data type that will be formatted as an HTML text field. Has 'minlength' and 'maxlength' attributes.</p>
<p>HTML::FormHandler::Field::Text</p>
<p><i>Select</i></p>
<p>A field formatted as a select element.</p>
<p>HTML::FormHandler::Field::Select</p>
<p><i>Checkbox</i></p>
<p>A field formatted as a checkbox. If not in params, will be forced to 'false' value by 'input_without_param' attribute (0 by default).</p>
<p>HTML::FormHandler::Field::Checkbox</p>
<p><i>Hidden</i></p>
<p>A hidden field.</p>
<p>HTML::FormHandler::Field::Hidden</p>
<p><i>Password</i></p>
<p>A password field. The value is not re-displayed.</p>
<p>HTML::FormHandler::Field::Password</p>
<p><i>TextArea</i></p>
<p>A textarea field. Has 'cols' and 'rows' attributes.</p>
<p>HTML::FormHandler::Field::TextArea</p>
<p><i>Upload</i></p>
<p>A file upload field that takes a filehandle or a Catalyst upload object (an object with a 'size' method).</p>
<p>HTML::FormHandler::Field::Upload</p>
<p><i>Submit</i></p>
<p>A submit field.</p>
<p>HTML::FormHandler::Field::Submit</p>
<p><i>Reset</i></p>
<p>A reset field.</p>
<p>HTML::FormHandler::Field::Reset</p> <h3>Complex Fields (Compound and Repeatable)</h3>
<p>These fields are complex fields which contain a fair amount of special code. They do not map to a single HTML element; they contain multiple subfields.</p>
<p><i>Compound</i></p>
<p>A compound field is a field that has sub-fields. Compound fields can be created in two ways: 1) using a field class, 2) by declaration.</p>
<p>To create a compound field class, you must extend HTML::FormHandler::Field::Compound and use HTML::FormHandler::Moose to allow declaring fields:</p>

<pre>  package MyApp::Field::Duration;
  use HTML::FormHandler::Moose;
  extends 'HTML::FormHandler::Field::Compound';
  has_field 'month' =&gt; (type =&gt; 'Integer');
  has_field 'day' =&gt; ( type =&gt; 'Integer' );
  has_field 'minutes' =&gt; ( type =&gt; 'Integer' );
</pre>
<p>Then in the form:</p>

<pre>  has_field 'my_duration' =&gt; ( type =&gt; '+Duration' );
</pre>
<p>To create a compound field by declaration, declare the containing compound field and subfields, prefixing the subfield names with the name of the containing compound field plus a dot:</p>

<pre>   package MyApp::Form;
   use HTML::FormHandler::Moose;
   extends 'HTML::FormHandler';
   has_field 'duration' =&gt; ( type =&gt; 'Compound' );
   has_field 'duration.month' =&gt; ( type =&gt; 'Integer' );
   has_field 'duration.day' =&gt; ( type =&gt; 'Integer' );
   has_field 'duration.year' =&gt; ( type =&gt; 'Integer' );
</pre>
<p>In an HTML form the name of the field must be the complete name with dots. The 'html_name' field attribute can be used to get this name, &quot;$field-&gt;html_name&quot;.</p>
<p>A compound field can be used for a database relation that will have only one row (belongs_to or has_one). If the relation has a compound primary key, you may need to provide the primary key columns, either through hidden fields or by setting them in the &quot;$form-&gt;value&quot; hash before 'update_model' is called.</p>
<p>See also HTML::FormHandler::Field::Compound.</p>
<p><i>Repeatable</i></p>
<p>Repeatable fields are used for arrays of compound fields.</p>

<pre>   has_field 'addresses' =&gt; ( type =&gt; 'Repeatable' );
   has_field 'addresses.address_id' =&gt; ( type =&gt; 'PrimaryKey' );
   has_field 'addresses.street';
   has_field 'addresses.city';
   has_field 'addresses.country' =&gt; ( type =&gt; 'Select' );
</pre>
<p>The arrays will be built from arrays passed in the params, or from related ('has_many') rows in the database.</p>
<p>It is also used for arrays of single fields using the 'contains' keyword:</p>

<pre>  has_field 'tags' =&gt; ( type =&gt; 'Repeatable' );
  has_field 'tags.contains' =&gt; ( type =&gt; '+Tag' );
</pre>
<p>See HTML::FormHandler::Field::Repeatable for more information.</p> <h3>Text Fields</h3>
<p>Fields subclassed from the Text field.</p>
<p><i>Text</i></p>
<p>Text field.</p>
<p>HTML::FormHandler::Field::Text</p>
<p><i>Money</i></p>
<p>Positive or negative real value, formatted to two decimal places.</p>
<p>HTML::FormHandler::Field::Money</p>
<p><i>Date</i></p>
<p>Date field that can be used by jQuery datepicker plugin.</p>
<p>HTML::FormHandler::Field::Date</p>
<p><i>DateMDY</i></p>
<p>A subclass of 'Date' with the &quot;%m/%d/%Y&quot; format.</p>
<p>HTML::FormHandler::Field::DateMDY</p>
<p><i>Email</i></p>
<p>Uses Email::Valid for validation.</p>
<p>HTML::FormHandler::Field::Email</p>
<p><i>Integer</i></p>
<p>Positive and negative integers. Can use range_start and range_end.</p>
<p>HTML::FormHandler::Field::Integer</p>
<p><i>PosInteger</i></p>
<p>A positive integer field.</p>
<p>HTML::FormHandler::Field::PosInteger</p>
<p><i>Float</i></p>
<p>Float field that allows you to set size, precision, decimal_symbol, and decimal_symbol_for_db.</p>
<p>HTML::FormHandler::Field::Float</p>
<p><i>TextCSV</i></p>
<p>A text field that takes multiple values from a database and converts them to comma-separated values. This is intended for javascript fields that require that, such as 'select2'. This is the only 'multiple' text field. This text field would be a select-type field for the user.</p>
<p>HTML::FormHandler::Field::TextCSV</p> <h3>Compound Fields</h3>
<p>Fields subclassed from 'Compound'.</p>
<p><i>Compound</i></p>
<p>HTML::FormHandler::Field::Compound</p>
<p><i>Repeatable</i></p>
<p>HTML::FormHandler::Field::Repeatable</p>
<p><i>Duration</i></p>
<p>Compound field with possible subfields: years, months, weeks, days, hours, minutes, seconds, nanoseconds.</p>
<p>HTML::FormHandler::Field::Duration</p>
<p><i>DateTime</i></p>
<p>A compound field that requires you to provide the subfields that you want. (month/day/year/hour/minutes)</p>
<p>HTML::FormHandler::Field::DateTime</p> <h3>Checkbox Fields</h3>
<p>Fields that inherit from 'Checkbox'.</p>
<p><i>Checkbox</i></p>
<p>HTML::FormHandler::Field::Checkbox</p>
<p><i>Boolean</i></p>
<p>Checkbox that return 1 or 0.</p>
<p>HTML::FormHandler::Field::Boolean</p> <h3>Select Fields</h3>
<p>Fields that inherit from 'Select'.</p>
<p><i>Select</i></p>
<p>HTML::FormHandler::Field::Select</p>
<p><i>Multiple</i></p>
<p>Multiple select. Also sorts the selected options to the top of the select list.</p>
<p>HTML::FormHandler::Field::Multiple</p> <h3>SelectCSV</h3>
<p>A multiple select field for comma-separated values in the database. It expects database values like: '1,5,7'. The string will be inflated into an arrayref for validation and form filling, and will be deflated into a comma-separated string in the output value.</p>
<p>HTML::FormHandler::Field::SelectCSV</p>
<p><i>BoolSelect</i></p>
<p>A field with three possible values: empty/0/1.</p>
<p>HTML::FormHandler::Field::BoolSelect</p>
<p><i>Hour</i></p>
<p>Integer select range field from 0-23.</p>
<p>HTML::FormHandler::Field::Hour</p>
<p><i>Second</i></p>
<p>Select field with range from 0-59.</p>
<p>HTML::FormHandler::Field::Second</p>
<p><i>IntRange</i></p>
<p>An integer select field. Can set label format with 'label_format'.</p>
<p>HTML::FormHandler::Field::IntRange</p>
<p><i>Month</i></p>
<p>Select field with range from 1 - 12.</p>
<p>HTML::FormHandler::Field::Month</p>
<p><i>MonthDay</i></p>
<p>Select field with range from 1 - 31.</p>
<p>HTML::FormHandler::Field::MonthDay</p>
<p><i>MonthName</i></p>
<p>Select field with month name labels, value 1-12.</p>
<p>HTML::FormHandler::Field::MonthName</p>
<p><i>Minute</i></p>
<p>Select field with range from 0-59.</p>
<p>HTML::FormHandler::Field::Minute</p>
<p><i>Weekday</i></p>
<p>A select field where the labels are the names of the week, and the values are 0-6.</p>
<p>HTML::FormHandler::Field::Weekday</p>
<p><i>Year</i></p>
<p>Select field providing year list 5 years back and 10 years forward.</p>
<p>HTML::FormHandler::Field::Year</p> <h3>NoValue fields</h3>
<p>Fields that inherit from 'NoValue'. None of these fields will provide a 'value' in the &quot;$form-&gt;value&quot; hashref.</p>
<p><i>NoValue</i></p>
<p>Base class for fields that don't produce a 'value'.</p>
<p>HTML::FormHandler::Field::NoValue</p>
<p><i>Submit</i></p>
<p>HTML::FormHandler::Field::Submit</p>
<p><i>Reset</i></p>
<p>HTML::FormHandler::Field::Reset</p>
<p><i>Button</i></p>
<p>Button field that is rendered by the Button widget.</p>
<p>HTML::FormHandler::Field::Button</p>
<p><i>Display</i></p>
<p>Non-data field used for inserting HTML into the form. Probably now better handled by a Block or a rendering tag.</p>
<p>HTML::FormHandler::Field::Display</p>
<p><i>AddElement</i></p>
<p>Example field for adding a repeatable element.</p>
<p>HTML::FormHandler::Field::AddElement</p>
<p><i>RmElement</i></p>
<p>Example field for removing a repeatable element</p>
<p>HTML::FormHandler::Field::RmElement</p>
<p><i>NonEditable</i></p>
<p>For Bootstrap-style non-editable fields.</p> <h3>TextArea fields</h3>
<p>Fields that inherit from 'TextArea'.</p>
<p><i>TextArea</i></p>
<p>HTML::FormHandler::Field::TextArea</p> <h3>Password fields</h3>
<p><i>Password</i></p>
<p>Password field. Sets 'noupdate' flag if empty and not required.</p>
<p>HTML::FormHandler::Field::Password</p>
<p><i>PasswordConf</i></p>
<p>Password confirmation field.</p>
<p>HTML::FormHandler::Field::PasswordConf</p> <h3>Other fields</h3>
<p>These fields inherit just from 'Field'.</p>
<p><i>File</i></p>
<p>A file field that does no processing. Most people probably want to use 'Upload' instead.</p>
<p>HTML::FormHandler::Field::File</p>
<p><i>PrimaryKey</i></p>
<p>Hidden field that provides the primary key for Repeatable fields.</p>
<p>HTML::FormHandler::Field::PrimaryKey</p>
<p><i>Captcha</i></p>
<p>A Captcha field using GD::SecurityImage. Requires the use of the HTML::FormHandler::TraitFor::Captcha role, or similar code.</p>
<p>HTML::FormHandler::Field::Captcha</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
