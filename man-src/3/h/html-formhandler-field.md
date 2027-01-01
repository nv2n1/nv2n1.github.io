---
title: "HTML::FormHandler::Field(3)"
name: "html-formhandler-field"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field/"
description: "HTML::FormHandler::Field – base class for fields"
---

<p>HTML::FormHandler::Field – base class for fields</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Instances of Field subclasses are generally built by HTML::FormHandler from 'has_field' declarations or the field_list, but they can also be constructed using new for test purposes (since there's no standard way to add a field to a form after construction).</p><pre><code>    use HTML::FormHandler::Field::Text;
    my $field = HTML::FormHandler::Field::Text-&gt;new( name =&gt; $name, ... );</code></pre><p>In your custom field class:</p><pre><code>    package MyApp::Field::MyText;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler::Field::Text';
    has 'my_attribute' =&gt; ( isa =&gt; 'Str', is =&gt; 'rw' );
    apply [ { transform =&gt; sub { ... } },
            { check =&gt; ['fighter', 'bard', 'mage' ], message =&gt; '....' }
          ];
    1;</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for form fields. The 'type' of a field class is used in the FormHandler field_list or has_field to identify which field class to load from the 'field_name_space' (or directly, when prefixed with '+'). If the type is not specified, it defaults to Text.</p>
<p>See HTML::FormHandler::Manual::Fields for a list of the fields and brief descriptions of their structure.</p> <h2>ATTRIBUTES</h2> <h3>Names, types, accessor</h3>
<dl> 
<dt>name</dt> 
<dd>The name of the field. Used in the HTML form. Often a db accessor. The only required attribute.</dd> 
<dt>type</dt> 
<dd>The class or type of the field. The 'type' of HTML::FormHandler::Field::Money is 'Money'. Classes that you define yourself are prefixed with '+'.</dd> 
<dt>accessor</dt> 
<dd>If the name of your field is different than your database accessor, use this attribute to provide the accessor.</dd> 
<dt>full_name</dt> 
<dd>The name of the field with all parents:  <pre>   'event.start_date.month'
    </pre> </dd> 
<dt>full_accessor</dt> 
<dd>The field accessor with all parents.</dd> 
<dt>html_name</dt> 
<dd>The full_name plus the form name if 'html_prefix' is set.</dd> 
<dt>input_param</dt> 
<dd>By default we expect an input parameter based on the field name. This allows you to look for a different input parameter.</dd>
</dl> <h3>Field data</h3>
<dl> 
<dt>inactive, is_inactive, is_active</dt> 
<dd>Set the 'inactive' attribute to 1 if this field is inactive. The 'inactive' attribute that isn't set or is set to 0 will make a field 'active'. This provides a way to define fields in the form and selectively set them to inactive. There is also an '_active' attribute, for internal use to indicate that the field has been activated/inactivated on 'process' by the form's 'active'/'inactive' attributes. <p>You can use the is_inactive and is_active methods to check whether this particular field is active.</p>  <pre>   if( $form-&gt;field('foo')-&gt;is_active ) { ... }
    </pre> </dd> 
<dt>input</dt> 
<dd>The input string from the parameters passed in.</dd> 
<dt>value</dt> 
<dd>The value as it would come from or go into the database, after being acted on by inflations/deflations and transforms. Used to construct the &quot;$form-&gt;values&quot; hash. Validation and constraints act on 'value'. <p>See also HTML::FormHandler::Manual::InflationDeflation.</p> </dd> 
<dt>fif</dt> 
<dd>Values used to fill in the form. Read only. Use a deflation to get from 'value' to 'fif' if an inflator was used. Use 'fif_from_value' attribute if you want to use the field 'value' to fill in the form.  <pre>   [% form.field('title').fif %]
    </pre> </dd> 
<dt>init_value</dt> 
<dd>Initial value populated by init_from_object. You can tell if a field has changed by comparing 'init_value' and 'value'. Read only.</dd> 
<dt>input_without_param</dt> 
<dd>Input for this field if there is no param. Set by default for Checkbox, and Select, since an unchecked checkbox or unselected pulldown does not return a parameter.</dd>
</dl> <h3>Form, parent</h3>
<dl> 
<dt>form</dt> 
<dd>A reference to the containing form.</dd> 
<dt>parent</dt> 
<dd>A reference to the parent of this field. Compound fields are the parents for the fields they contain.</dd>
</dl> <h3>Errors</h3>
<dl> 
<dt>errors</dt> 
<dd>Returns the error list for the field. Also provides 'num_errors', 'has_errors', 'push_errors' and 'clear_errors' from Array trait. Use 'add_error' to add an error to the array if you want to use a MakeText language handle. Default is an empty list.</dd> 
<dt>add_error</dt> 
<dd>Add an error to the list of errors. Error message will be localized using '_localize' method. See also HTML::FormHandler::TraitFor::I18N.  <pre>    return $field-&gt;add_error( 'bad data' ) if $bad;
    </pre> <p>The first argument is the localization FORMAT, which for a Locale::Maketext handle means bracket notation in it is compiled and executed. Do not build that argument out of submitted data: a value containing a &quot;[...]&quot; group would be run as a method call rather than shown. Pass the value as an argument instead, where it is inert:</p>  <pre>    # wrong -- the submitted value becomes part of the format
    $field-&gt;add_error( &quot;The value '&quot; . $field-&gt;value . &quot;' is not allowed&quot; );
    # right -- the format is yours, the value is just an argument
    $field-&gt;add_error( &quot;The value '[_1]' is not allowed&quot;, $field-&gt;value );
    </pre> </dd> 
<dt>error_fields</dt> 
<dd>Compound fields will have an array of errors from the subfields.</dd> 
<dt>localize_meth</dt> 
<dd>Set the method used to localize.</dd>
</dl> <h3>Attributes for creating HTML</h3>
<p>The 'element_attr' hashref attribute can be used to set arbitrary HTML attributes on a field's input tag.</p>

<pre>   has_field 'foo' =&gt; ( element_attr =&gt; { readonly =&gt; 1, my_attr =&gt; 'abc' } );
</pre>
<p>Note that the 'id' and 'type' attributes are not set using element_attr. Use the field's 'id' attribute (or 'build_id_method') to set the id.</p>
<p>The 'label_attr' hashref is for label attributes, and the 'wrapper_attr' is for attributes on the wrapping element (a 'div' for the standard 'simple' wrapper).</p>
<p>A 'javascript' key in one of the '_attr' hashes will be inserted into the element as-is.</p>
<p>The following are used in rendering HTML, but are handled specially.</p>

<pre>   label       - Text label for this field. Defaults to ucfirst field name.
   build_label_method - coderef for constructing the label
   wrap_label_method - coderef for constructing a wrapped label
   id          - Useful for javascript (default is html_name. to prefix with
                 form name, use 'html_prefix' in your form)
   build_id_method - coderef for constructing the id
   render_filter - Coderef for filtering fields before rendering. By default
                 changes &gt;, &lt;, &amp;, &quot; to the html entities
   disabled    - Boolean to set field disabled
</pre>
<p>The order attribute may be used to set the order in which fields are rendered.</p>

<pre>   order       - Used for sorting errors and fields. Built automatically,
                 but may also be explicitly set
</pre>
<p>The following are discouraged. Use 'element_attr', 'label_attr', and 'wrapper_attr' instead.</p>

<pre>   title       - instead use element_attr =&gt; { title =&gt; '...' }
   style       - instead use element_attr =&gt; { style =&gt; '...' }
   tabindex    - instead use element_attr =&gt; { tabindex =&gt; 1 }
   readonly    - instead use element_attr =&gt; { readonly =&gt; 'readonly' }
</pre>
<p>Rendering of the various HTML attributes is done by calling the 'process_attrs' function (from HTML::FormHandler::Render::Util) and passing in a method that adds in error classes, provides backward compatibility with the deprecated attributes, etc.</p>

<pre>    attribute hashref  class attribute        wrapping method
    =================  =================      ================
    element_attr       element_class          element_attributes
    label_attr         label_class            label_attributes
    wrapper_attr       wrapper_class          wrapper_attributes
                       element_wrapper_class  element_wrapper_attributes
</pre>
<p>('element_wrapper' is for an inner div around the input element, not including the label. Used for Bootstrap3 rendering, but also available in the Simple wrapper.) The slots for the class attributes are arrayrefs; they will coerce a string into an arrayref. In addition, these 'wrapping methods' call a hook method in the form class, 'html_attributes', which you can use to customize and localize the various attributes. (Field types: 'element', 'wrapper', 'label')</p>

<pre>   sub html_attributes {
       my ( $self, $field, $type, $attr ) = @_;
       $attr-&gt;{class} = 'label' if $type eq 'label';
       return $attr;
   }
</pre>
<p>The 'process_attrs' function will also handle an array of strings, such as for the 'class' attribute.</p> <h3>tags</h3>
<p>A hashref containing flags and strings for use in the rendering code. The value of a tag can be a string, a coderef (accessed as a method on the field) or a block specified with a percent followed by the blockname ('%blockname').</p>
<p>Retrieve a tag with 'get_tag'. It returns a '' if the tag doesn't exist.</p>
<p>This attribute used to be named 'widget_tags', which is deprecated.</p> <h3>html5_type_attr [string]</h3>
<p>This string is used when rendering an input element as the value for the type attribute. It is used when the form has the is_html5 flag on.</p> <h3>widget</h3>
<p>The 'widget' attribute is used in rendering, so if you are not using FormHandler's rendering facility, you don't need this attribute. It is used in generating HTML, in templates and the rendering roles. Fields of different type can use the same widget.</p>
<p>This attribute is set in the field classes, or in the fields defined in the form. If you want a new widget type, create a widget role, such as MyApp::Form::Widget::Field::MyWidget. Provide the name space in the 'widget_name_space' attribute, and set the 'widget' of your field to the package name after the Field/Form/Wrapper:</p>

<pre>   has_field 'my_field' =&gt; ( widget =&gt; 'MyWidget' );
</pre>
<p>If you are using a template based rendering system you will want to create a widget template. (see HTML::FormHandler::Manual::Templates)</p>
<p>Widget types for some of the provided field classes:</p>

<pre>    Widget                 : Field classes
    -----------------------:---------------------------------
    Text                   : Text, Integer
    Checkbox               : Checkbox, Boolean
    RadioGroup             : Select, Multiple, IntRange (etc)
    Select                 : Select, Multiple, IntRange (etc)
    CheckboxGroup          : Multiple select
    TextArea               : TextArea
    Compound               : Compound, Repeatable, DateTime
    Password               : Password
    Hidden                 : Hidden
    Submit                 : Submit
    Reset                  : Reset
    NoRender               :
    Upload                 : Upload
</pre>
<p>Widget roles are automatically applied to field classes unless they already have a 'render' method, and if the 'no_widgets' flag in the form is not set.</p>
<p>You can create your own widget roles and specify the namespace in 'widget_name_space'. In the form:</p>

<pre>    has '+widget_name_space' =&gt; ( default =&gt; sub { ['MyApp::Widget'] } );
</pre>
<p>If you want to use a fully specified role name for a widget, you can prefix it with a '+':</p>

<pre>   widget =&gt; '+MyApp::Widget::SomeWidget'
</pre>
<p>For more about widgets, see HTML::FormHandler::Manual::Rendering.</p> <h3>Flags</h3>
<pre>   password  - prevents the entered value from being displayed in the form
   writeonly - The initial value is not taken from the database
   noupdate  - Do not update this field in the database (does not appear in $form-&gt;value)
</pre> <h3>Defaults</h3>
<p>See also the documentation on &quot;Defaults&quot; in HTML::FormHandler::Manual::Intro.</p>
<dl> 
<dt>default_method, set_default</dt> 
<dd>Supply a coderef (which will be a method on the field) with 'default_method' or the name of a form method with 'set_default' (which will be a method on the form). If not specified and a form method with a name of &quot;default_&lt;field_name&gt;&quot; exists, it will be used.</dd> 
<dt>default</dt> 
<dd>Provide an initial value just like the 'set_default' method, except in the field declaration:  <pre>  has_field 'bax' =&gt; ( default =&gt; 'Default bax' );
    </pre> <p>FormHandler has flipped back and forth a couple of times about whether a default specified in the has_field definition should override values provided in an initial item or init_object. Sometimes people want one behavior, and sometimes the other. Now 'default' does *not* override.</p> <p>If you pass in a model object with &quot;item =&gt; $row&quot; or an initial object with &quot;init_object =&gt; {....}&quot; the values in that object will be used instead of values provided in the field definition with 'default' or 'default_fieldname'. If you want defaults that override or supplement the item/init_object, you can use the form flags 'use_defaults_over_obj', 'use_init_obj_over_item', and 'use_init_obj_when_no_accessor_in_item'.</p> <p>You could also put your defaults into your row or init_object instead.</p> </dd> 
<dt>default_over_obj</dt> 
<dd>This is deprecated; look into using 'use_defaults_over_obj' or 'use_init_obj_over_item' flags instead. They allow using the standard 'default' attribute. <p>Allows setting defaults which will override values provided with an item/init_object. (And only those. Will not be used for defaults without an item/init_object.)</p>  <pre>   has_field 'quux' =&gt; ( default_over_obj =&gt; 'default quux' );
    </pre> <p>At this time there is no equivalent of 'set_default', but the type of the attribute is not defined so you can provide default values in a variety of other ways, including providing a trait which does 'build_default_over_obj'. For examples, see tests in the distribution.</p> </dd>
</dl> <h2>Constraints and Validations</h2>
<p>See also HTML::FormHandler::Manual::Validation.</p> <h3>Constraints set in attributes</h3>
<dl> 
<dt>required</dt> 
<dd>Flag indicating whether this field must have a value</dd> 
<dt>unique</dt> 
<dd>For DB field - check for uniqueness. Action is performed by the DB model.</dd> 
<dt>messages</dt> 
<dd> <pre>    messages =&gt; { required =&gt; '...', unique =&gt; '...' }
    </pre> <p>Set messages created by FormHandler by setting in the 'messages' hashref. Some field subclasses have additional settable messages.</p> <p>required: Error message text added to errors if required field is not present. The default is &quot;Field &lt;field label&gt; is required&quot;.</p> </dd> 
<dt>range_start</dt> 
 
<dt>range_end</dt> 
<dd>Field values are validated against the specified range if one or both of range_start and range_end are set and the field does not have 'options'. <p>The IntRange field uses this range to create a select list with a range of integers.</p> <p>In a FormHandler field_list:</p>  <pre>    age =&gt; {
        type            =&gt; 'Integer',
        range_start     =&gt; 18,
        range_end       =&gt; 120,
    }
    </pre> </dd> 
<dt>not_nullable</dt> 
<dd>Fields that contain 'empty' values such as '' are changed to undef in the validation process. If this flag is set, the value is not changed to undef. If your database column requires an empty string instead of a null value (such as a NOT NULL column), set this attribute.  <pre>    has_field 'description' =&gt; (
        type =&gt; 'TextArea',
        not_nullable =&gt; 1,
    );
    </pre> <p>This attribute is also used when you want an empty array to stay an empty array and not be set to undef.</p> <p>It's also used when you have a compound field and you want the 'value' returned to contain subfields with undef, instead of the whole field to be undef.</p> </dd>
</dl> <h3>apply</h3>
<p>Use the 'apply' keyword to specify an ArrayRef of constraints and coercions to be executed on the field at validate_field time.</p>

<pre>   has_field 'test' =&gt; (
      apply =&gt; [ 'MooseType',
                 { check =&gt; sub {...}, message =&gt; { } },
                 { transform =&gt; sub { ... lc(shift) ... } }
               ],
   );
</pre>
<p>See more documentation in HTML::FormHandler::Manual::Validation.</p> <h3>trim</h3>
<p>An action to trim the field. By default this contains a transform to strip beginning and trailing spaces. Set this attribute to null to skip trimming, or supply a different transform.</p>

<pre>  trim =&gt; { transform =&gt; sub {
      my $string = shift;
      $string =~ s/^\s+//;
      $string =~ s/\s+$//;
      return $string;
  } }
  trim =&gt; { type =&gt; MyTypeConstraint }
</pre>
<p>Trimming is performed before any other defined actions.</p> <h3>Inflation/deflation</h3>
<p>There are a number of methods to provide finely tuned inflation and deflation:</p>
<dl> 
<dt>inflate_method</dt> 
<dd>Inflate to a data format desired for validation.</dd> 
<dt>deflate_method</dt> 
<dd>Deflate to a string format for presenting in HTML.</dd> 
<dt>inflate_default_method</dt> 
<dd>Modify the 'default' provided by an 'item' or 'init_object'.</dd> 
<dt>deflate_value_method</dt> 
<dd>Modify the value returned by &quot;$form-&gt;value&quot;.</dd> 
<dt>deflation</dt> 
<dd>Another way of providing a deflation method.</dd> 
<dt>transform</dt> 
<dd>Another way of providing an inflation method.</dd>
</dl>
<p>Normally if you have a deflation, you will need a matching inflation. There are two different flavors of inflation/deflation: one for inflating values to a format needed for validation and deflating for output, the other for inflating the initial provided values (usually from a database row) and deflating them for the 'values' returned.</p>
<p>See HTML::FormHandler::Manual::InflationDeflation.</p> <h2>Processing and validating the field</h2> <h3>validate_field</h3>
<p>This is the base class validation routine. Most users will not do anything with this. It might be useful for method modifiers, if you want code that executed before or after the validation process.</p> <h3>validate</h3>
<p>This field method can be used in addition to or instead of 'apply' actions in custom field classes. It should validate the field data and set error messages on errors with &quot;$field-&gt;add_error&quot;.</p>

<pre>    sub validate {
        my $field = shift;
        my $value = $field-&gt;value;
        return $field-&gt;add_error( ... ) if ( ... );
    }
</pre> <h3>validate_method, set_validate</h3>
<p>Supply a coderef (which will be a method on the field) with 'validate_method' or the name of a form method with 'set_validate' (which will be a method on the form). If not specified and a form method with a name of &quot;validate_&lt;field_name&gt;&quot; exists, it will be used.</p>
<p>Periods in field names will be replaced by underscores, so that the field 'addresses.city' will use the 'validate_addresses_city' method for validation.</p>

<pre>   has_field 'my_foo' =&gt; ( validate_method =&gt; \&amp;my_foo_validation );
   sub my_foo_validation { ... }
   has_field 'title' =&gt; ( isa =&gt; 'Str', set_validate =&gt; 'check_title' );
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
