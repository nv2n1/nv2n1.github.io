---
title: "HTML::FormHandler(3)"
name: "html-formhandler"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler/"
description: "HTML::FormHandler – HTML forms using Moose"
---

<p>HTML::FormHandler – HTML forms using Moose</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>See the manual at HTML::FormHandler::Manual.</p><pre><code>    use HTML::FormHandler; # or a custom form: use MyApp::Form::User;
    my $form = HTML::FormHandler-&gt;new( .... );
    $form-&gt;process( params =&gt; $params );
    my $rendered_form = $form-&gt;render;
    if( $form-&gt;validated ) {
        # perform validated form actions
    }
    else {
        # perform non-validated actions
    }</code></pre><p>Or, if you want to use a form 'result' (which contains only the form values and error messages) instead:</p><pre><code>    use MyApp::Form; # or a generic form: use HTML::FormHandler;
    my $form = MyApp::Form-&gt;new( .... );
    my $result = $form-&gt;run( params =&gt; $params );
    if( $result-&gt;validated ) {
        # perform validated form actions
    }
    else {
        # perform non-validated actions
        $result-&gt;render;
    }</code></pre><p>An example of a custom form class:</p><pre><code>    package MyApp::Form::User;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
    use Moose::Util::TypeConstraints;
    has '+item_class' =&gt; ( default =&gt; 'User' );
    has_field 'name' =&gt; ( type =&gt; 'Text' );
    has_field 'age' =&gt; ( type =&gt; 'PosInteger', apply =&gt; [ 'MinimumAge' ] );
    has_field 'birthdate' =&gt; ( type =&gt; 'DateTime' );
    has_field 'birthdate.month' =&gt; ( type =&gt; 'Month' );
    has_field 'birthdate.day' =&gt; ( type =&gt; 'MonthDay' );
    has_field 'birthdate.year' =&gt; ( type =&gt; 'Year' );
    has_field 'hobbies' =&gt; ( type =&gt; 'Multiple' );
    has_field 'address' =&gt; ( type =&gt; 'Text' );
    has_field 'city' =&gt; ( type =&gt; 'Text' );
    has_field 'state' =&gt; ( type =&gt; 'Select' );
    has_field 'email' =&gt; ( type =&gt; 'Email' );
    has '+dependency' =&gt; ( default =&gt; sub {
          [ ['address', 'city', 'state'], ]
       }
    );
    subtype 'MinimumAge'
       =&gt; as 'Int'
       =&gt; where { $_ &gt; 13 }
       =&gt; message { "You are not old enough to register" };
    no HTML::FormHandler::Moose;
    1;</code></pre><p>A dynamic form - one that does not use a custom form class - may be created using the 'field_list' attribute to set fields:</p><pre><code>    my $form = HTML::FormHandler-&gt;new(
        name =&gt; 'user_form',
        item =&gt; $user,
        field_list =&gt; [
            'username' =&gt; {
                type  =&gt; 'Text',
                apply =&gt; [ { check =&gt; qr/^[0-9a-z]*\z/,
                   message =&gt; 'Contains invalid characters' } ],
            },
            'select_bar' =&gt; {
                type     =&gt; 'Select',
                options  =&gt; \@select_options,
                multiple =&gt; 1,
                size     =&gt; 4,
            },
        ],
    );</code></pre><p>FormHandler does not provide a custom controller for Catalyst because it isn't necessary. Interfacing to FormHandler is only a couple of lines of code. See HTML::FormHandler::Manual::Catalyst for more details, or Catalyst::Manual::Tutorial::09_AdvancedCRUD::09_FormHandler.</p><h2>DESCRIPTION</h2>
<p>*** Although documentation in this file provides some overview, it is mainly intended for API documentation. See HTML::FormHandler::Manual::Intro for an introduction, with links to other documentation.</p>
<p>HTML::FormHandler maintains a clean separation between form construction and form rendering. It allows you to define your forms and fields in a number of flexible ways. Although it provides renderers for HTML, you can define custom renderers for any kind of presentation.</p>
<p>HTML::FormHandler allows you to define form fields and validators. It can be used for both database and non-database forms, and will automatically update or create rows in a database. It can be used to process structured data that doesn't come from an HTML form.</p>
<p>One of its goals is to keep the controller/application program interface as simple as possible, and to minimize the duplication of code. In most cases, interfacing your controller to your form is only a few lines of code.</p>
<p>With FormHandler you shouldn't have to spend hours trying to figure out how to make a simple HTML change that would take one minute by hand. Because you _can_ do it by hand. Or you can automate HTML generation as much as you want, with template widgets or pure Perl rendering classes, and stay completely in control of what, where, and how much is done automatically. You can define custom renderers and display your rendered forms however you want.</p>
<p>You can split the pieces of your forms up into logical parts and compose complete forms from FormHandler classes, roles, fields, collections of validations, transformations and Moose type constraints. You can write custom methods to process forms, add any attribute you like, and use Moose method modifiers. FormHandler forms are Perl classes, so there's a lot of flexibility in what you can do.</p>
<p>HTML::FormHandler provides rendering through roles which are applied to form and field classes (although there's no reason you couldn't write a renderer as an external object either). There are currently two flavors: all-in-one solutions like HTML::FormHandler::Render::Simple and HTML::FormHandler::Render::Table that contain methods for rendering field widget classes, and the HTML::FormHandler::Widget roles, which are more atomic roles which are automatically applied to fields and form. See HTML::FormHandler::Manual::Rendering for more details. (And you can easily use hand-built forms - FormHandler doesn't care.)</p>
<p>The typical application for FormHandler would be in a Catalyst, DBIx::Class, Template Toolkit web application, but use is not limited to that. FormHandler can be used in any Perl application.</p>
<p>More Formhandler documentation and a tutorial can be found in the manual at HTML::FormHandler::Manual.</p> <h2>ATTRIBUTES and METHODS</h2> <h3>Creating a form with 'new'</h3>
<p>The new constructor takes name/value pairs:</p>

<pre>    MyForm-&gt;new(
        item    =&gt; $item,
    );
</pre>
<p>No attributes are required on new. The form's fields will be built from the form definitions. If no initial data object or defaults have been provided, the form will be empty. Most attributes can be set on either 'new' or 'process'. The common attributes to be passed in to the constructor for a database form are either item_id and schema or item:</p>

<pre>   item_id  - database row primary key
   item     - database row object
   schema   - (for DBIC) the DBIx::Class schema
</pre>
<p>The following are sometimes passed in, but are also often set in the form class:</p>

<pre>   item_class  - source name of row
   dependency  - (see dependency)
   field_list  - an array of field definitions
   init_object - a hashref or object to provide initial values
</pre>
<p>Examples of creating a form object with new:</p>

<pre>    my $form = MyApp::Form::User-&gt;new;
    # database form using a row object
    my $form = MyApp::Form::Member-&gt;new( item =&gt; $row );
    # a dynamic form (no form class has been defined)
    my $form = HTML::FormHandler::Model::DBIC-&gt;new(
        item_id         =&gt; $id,
        item_class    =&gt; 'User',
        schema          =&gt; $schema,
        field_list         =&gt; [
                name    =&gt; 'Text',
                active  =&gt; 'Boolean',
                submit_btn =&gt; 'Submit',
        ],
    );
</pre>
<p>See the model class for more information about 'item', 'item_id', 'item_class', and 'schema' (for the DBIC model). HTML::FormHandler::Model::DBIC.</p>
<p>FormHandler forms are handled in two steps: 1) create with 'new', 2) handle with 'process'. FormHandler doesn't care whether most parameters are set on new or process or update, but a 'field_list' argument must be passed in on 'new' since the fields are built at construction time.</p>
<p>If you want to update field attributes on the 'process' call, you can use an 'update_field_list' or 'defaults' hashref attribute , or subclass update_fields in your form. The 'update_field_list' hashref can be used to set any field attribute. The 'defaults' hashref will update only the 'default' attribute in the field. (There are a lot of ways to set defaults. See HTML::FormHandler::Manual::Defaults.)</p>

<pre>   $form-&gt;process( defaults =&gt; { foo =&gt; 'foo_def', bar =&gt; 'bar_def' } );
   $form-&gt;process( update_field_list =&gt; { foo =&gt; { label =&gt; 'New Label' } });
</pre>
<p>Field results are built on the 'new' call, but will then be re-built on the process call. If you always use 'process' before rendering the form, accessing fields, etc, you can set the 'no_preload' flag to skip this step.</p> <h3>Processing the form</h3>
<p><i>process</i></p>
<p>Call the 'process' method on your form to perform validation and update. A database form must have either an item (row object) or a schema, item_id (row primary key), and item_class (usually set in the form). A non-database form requires only parameters.</p>

<pre>   $form-&gt;process( item =&gt; $book, params =&gt; $c-&gt;req-&gt;parameters );
   $form-&gt;process( item_id =&gt; $item_id,
       schema =&gt; $schema, params =&gt; $c-&gt;req-&gt;parameters );
   $form-&gt;process( params =&gt; $c-&gt;req-&gt;parameters );
</pre>
<p>This process method returns the 'validated' flag (&quot;$form-&gt;validated&quot;). If it is a database form and the form validates, the database row will be updated.</p>
<p>After the form has been processed, you can get a parameter hashref suitable for using to fill in the form from &quot;$form-&gt;fif&quot;. A hash of inflated values (that would be used to update the database for a database form) can be retrieved with &quot;$form-&gt;value&quot;.</p>
<p>If you don't want to update the database on this process call, you can set the 'no_update' flag:</p>

<pre>   $form-&gt;process( item =&gt; $book, params =&gt; $params, no_update =&gt; 1 );
</pre>
<p><i>params</i></p>
<p>Parameters are passed in when you call 'process'. HFH gets data to validate and store in the database from the params hash. If the params hash is empty, no validation is done, so it is not necessary to check for POST before calling &quot;$form-&gt;process&quot;. (Although see the 'posted' option for complications.)</p>
<p>Params can either be in the form of CGI/HTTP style params:</p>

<pre>   {
      user_name =&gt; &quot;Joe Smith&quot;,
      occupation =&gt; &quot;Programmer&quot;,
      'addresses.0.street' =&gt; &quot;999 Main Street&quot;,
      'addresses.0.city' =&gt; &quot;Podunk&quot;,
      'addresses.0.country' =&gt; &quot;UT&quot;,
      'addresses.0.address_id' =&gt; &quot;1&quot;,
      'addresses.1.street' =&gt; &quot;333 Valencia Street&quot;,
      'addresses.1.city' =&gt; &quot;San Francisco&quot;,
      'addresses.1.country' =&gt; &quot;UT&quot;,
      'addresses.1.address_id' =&gt; &quot;2&quot;,
   }
</pre>
<p>or as structured data in the form of hashes and lists:</p>

<pre>   {
      addresses =&gt; [
         {
            city =&gt; 'Middle City',
            country =&gt; 'GK',
            address_id =&gt; 1,
            street =&gt; '101 Main St',
         },
         {
            city =&gt; 'DownTown',
            country =&gt; 'UT',
            address_id =&gt; 2,
            street =&gt; '99 Elm St',
         },
      ],
      'occupation' =&gt; 'management',
      'user_name' =&gt; 'jdoe',
   }
</pre>
<p>CGI style parameters will be converted to hashes and lists for HFH to operate on.</p>
<p><i>posted</i></p>
<p>Note that FormHandler by default uses empty params as a signal that the form has not actually been posted, and so will not attempt to validate a form with empty params. Most of the time this works OK, but if you have a small form with only the controls that do not return a post parameter if unselected (checkboxes and select lists), then the form will not be validated if everything is unselected. For this case you can either add a hidden field as an 'indicator', or use the 'posted' flag:</p>

<pre>   $form-&gt;process( posted =&gt; ($c-&gt;req-&gt;method eq 'POST'), params =&gt; ... );
</pre>
<p>The 'posted' flag also works to prevent validation from being performed if there are extra params in the params hash and it is not a 'POST' request.</p> <h3>Getting data out</h3>
<p><i>fif (fill in form)</i></p>
<p>If you don't use FormHandler rendering and want to fill your form values in using some other method (such as with HTML::FillInForm or using a template) this returns a hash of values that are equivalent to params which you may use to fill in your form.</p>
<p>The fif value for a 'title' field in a TT form:</p>

<pre>   [% form.fif.title %]
</pre>
<p>Or you can use the 'fif' method on individual fields:</p>

<pre>   [% form.field('title').fif %]
</pre>
<p>If you use FormHandler to render your forms or field you probably won't use these methods.</p>
<p><i>value</i></p>
<p>Returns a hashref of all field values. Useful for non-database forms, or if you want to update the database yourself. The 'fif' method returns a hashref with the field names for the keys and the field's 'fif' for the values; 'value' returns a hashref with the field accessors for the keys, and the field's 'value' (possibly inflated) for the values.</p>
<p>Forms containing arrays to be processed with HTML::FormHandler::Field::Repeatable will have parameters with dots and numbers, like 'addresses.0.city', while the values hash will transform the fields with numbers to arrays.</p> <h3>Accessing and setting up fields</h3>
<p>Fields are declared with a number of attributes which are defined in HTML::FormHandler::Field. If you want additional attributes you can define your own field classes (or apply a role to a field class - see HTML::FormHandler::Manual::Cookbook). The field 'type' (used in field definitions) is the short class name of the field class, used when searching the 'field_name_space' for the field class.</p>
<p><i>has_field</i></p>
<p>The most common way of declaring fields is the 'has_field' syntax. Using the 'has_field' syntax sugar requires &quot; use HTML::FormHandler::Moose; &quot; or &quot; use HTML::FormHandler::Moose::Role; &quot; in a role. See HTML::FormHandler::Manual::Intro</p>

<pre>   use HTML::FormHandler::Moose;
   has_field 'field_name' =&gt; ( type =&gt; 'FieldClass', .... );
</pre>
<p><i>field_list</i></p>
<p>A 'field_list' is an array of field definitions which can be used as an alternative to 'has_field' in small, dynamic forms to create fields.</p>

<pre>    field_list =&gt; [
       field_one =&gt; {
          type =&gt; 'Text',
          required =&gt; 1
       },
       field_two =&gt; 'Text,
    ]
</pre>
<p>The field_list array takes elements which are either a field_name key pointing to a 'type' string or a field_name key pointing to a hashref of field attributes. You can also provide an array of hashref elements with the name as an additional attribute. The field list can be set inside a form class, when you want to add fields to the form depending on some other state, although you can also create all the fields and set some of them inactive.</p>

<pre>   sub field_list {
      my $self = shift;
      my $fields = $self-&gt;schema-&gt;resultset('SomeTable')-&gt;
                          search({user_id =&gt; $self-&gt;user_id, .... });
      my @field_list;
      while ( my $field = $fields-&gt;next )
      {
         &lt; create field list &gt;
      }
      return \@field_list;
   }
</pre>
<p><i>update_field_list</i></p>
<p>Used to dynamically set particular field attributes on the 'process' (or 'run') call. (Will not create fields.)</p>

<pre>    $form-&gt;process( update_field_list =&gt; {
       foo_date =&gt; { format =&gt; '%m/%e/%Y', date_start =&gt; '10-01-01' } },
       params =&gt; $params );
</pre>
<p>The 'update_field_list' is processed by the 'update_fields' form method, which can also be used in a form to do specific field updates:</p>

<pre>    sub update_fields {
        my $self = shift;
        $self-&gt;field('foo')-&gt;temp( 'foo_temp' );
        $self-&gt;field('bar')-&gt;default( 'foo_value' );
        $self-&gt;next::method();
    }
</pre>
<p>(Note that you although you can set a field's 'default', you can't set a field's 'value' directly here, since it will be overwritten by the validation process. Set the value in a field validation method.)</p>
<p><i>update_subfields</i></p>
<p>Yet another way to provide settings for the field, except this one is intended for use in roles and compound fields, and is only executed when the form is initially built. It takes the same field name keys as 'update_field_list', plus 'all', 'by_flag', and 'by_type'.</p>

<pre>    sub build_update_subfields {{
        all =&gt; { tags =&gt; { wrapper_tag =&gt; 'p' } },
        foo =&gt; { element_class =&gt; 'blue' },
    }}
</pre>
<p>The 'all' hash key will apply updates to all fields. (Conflicting attributes in a field definition take precedence.)</p>
<p>The 'by_flag' hash key will apply updates to fields with a particular flag. The currently supported subkeys are 'compound', 'contains', and 'repeatable'. (For repeatable instances, in addition to 'contains' you can also use the 'repeatable' key and the 'init_contains' attribute.) This is useful for turning on the rendering wrappers for compounds and repeatables, which are off by default. (The repeatable instances are wrapped by default.)</p>

<pre>    sub build_update_subfields {{
        by_flag =&gt; { compound =&gt; { do_wrapper =&gt; 1 } },
        by_type =&gt; { Select =&gt; { element_class =&gt; ['sel_elem'] } },
    }}
</pre>
<p>The 'by_type' hash key will provide values to all fields of a particular type.</p>
<p><i>defaults</i></p>
<p>This is a more specialized version of the 'update_field_list'. It can be used to provide 'default' settings for fields, in a shorthand way (you don't have to say 'default' for every field).</p>

<pre>   $form-&gt;process( defaults =&gt; { foo =&gt; 'this_foo', bar =&gt; 'this_bar' }, ... );
</pre>
<p><i>active/inactive</i></p>
<p>A field can be marked 'inactive' and set to active at new or process time by specifying the field name in the 'active' array:</p>

<pre>   has_field 'foo' =&gt; ( type =&gt; 'Text', inactive =&gt; 1 );
   ...
   my $form = MyApp::Form-&gt;new( active =&gt; ['foo'] );
   ...
   $form-&gt;process( active =&gt; ['foo'] );
</pre>
<p>Or a field can be a normal active field and set to inactive at new or process time:</p>

<pre>   has_field 'bar';
   ...
   my $form = MyApp::Form-&gt;new( inactive =&gt; ['foo'] );
   ...
   $form-&gt;process( inactive =&gt; ['foo'] );
</pre>
<p>Fields specified as active/inactive on new will have the form's inactive/active arrayref cleared and the field's inactive flag set appropriately, so that the state will be effective for the life of the form object. Fields specified as active/inactive on 'process' will have the field's '_active' flag set for the life of the request (the _active flag will be cleared when the form is cleared).</p>
<p>The 'sorted_fields' method returns only active fields, sorted according to the 'order' attribute. The 'fields' method returns all fields.</p>

<pre>   foreach my $field ( $self-&gt;sorted_fields ) { ... }
</pre>
<p>You can test whether a field is active by using the field 'is_active' and 'is_inactive' methods.</p>
<p><i>field_name_space</i></p>
<p>Use to look for field during form construction. If a field is not found with the field_name_space (or HTML::FormHandler/HTML::FormHandlerX), the 'type' must start with a '+' and be the complete package name.</p>
<p><i>fields</i></p>
<p>The array of fields, objects of HTML::FormHandler::Field or its subclasses. A compound field will itself have an array of fields, so this is a tree structure.</p>
<p><i>sorted_fields</i></p>
<p>Returns those fields from the fields array which are currently active. This is the method that returns the fields that are looped through when rendering.</p>
<p><i>field($name), subfield($name)</i></p>
<p>'field' is the method that is usually called to access a field:</p>

<pre>    my $title = $form-&gt;field('title')-&gt;value;
    [% f = form.field('title') %]
    my $city = $form-&gt;field('addresses.0.city')-&gt;value;
</pre>
<p>Pass a second true value to die on errors.</p>
<p>Since fields are searched for using the form as a base, if you want to find a sub field in a compound field method, the 'subfield' method may be more useful, since you can search starting at the current field. The 'chained' method also works:</p>

<pre>    -- in a compound field --
    $self-&gt;field('media.caption'); # fails
    $self-&gt;field('media')-&gt;field('caption'); # works
    $self-&gt;subfield('media.caption'); # works
</pre> <h3>Constraints and validation</h3>
<p>Most validation is performed on a per-field basis, and there are a number of different places in which validation can be performed.</p>
<p>See also HTML::FormHandler::Manual::Validation.</p>
<p><i>Form class validation for individual fields</i></p>
<p>You can define a method in your form class to perform validation on a field. This method is the equivalent of the field class validate method except it is in the form class, so you might use this validation method if you don't want to create a field subclass.</p>
<p>It has access to the form ($self) and the field. This method is called after the field class 'validate' method, and is not called if the value for the field is empty ('', undef). (If you want an error message when the field is empty, use the 'required' flag and message or the form 'validate' method.) The name of this method can be set with 'set_validate' on the field. The default is 'validate_' plus the field name:</p>

<pre>   sub validate_testfield { my ( $self, $field ) = @_; ... }
</pre>
<p>If the field name has dots they should be replaced with underscores.</p>
<p>Note that you can also provide a coderef which will be a method on the field:</p>

<pre>   has_field 'foo' =&gt; ( validate_method =&gt; \&amp;validate_foo );
</pre>
<p><i>validate</i></p>
<p>This is a form method that is useful for cross checking values after they have been saved as their final validated value, and for performing more complex dependency validation. It is called after all other field validation is done, and whether or not validation has succeeded, so it has access to the post-validation values of all the fields.</p>
<p>This is the best place to do validation checks that depend on the values of more than one field.</p> <h3>Accessing errors</h3>
<p>Also see HTML::FormHandler::Manual::Errors.</p>
<p>Set an error in a field with &quot;$field-&gt;add_error('some error string');&quot;. Set a form error not tied to a specific field with &quot;$self-&gt;add_form_error('another error string');&quot;. The 'add_error' and 'add_form_error' methods call localization. If you want to skip localization for a particular error, you can use 'push_errors' or 'push_form_errors' instead.</p>

<pre>  has_errors - returns true or false
  error_fields - returns list of fields with errors
  errors - returns array of error messages for the entire form
  num_errors - number of errors in form
</pre>
<p>Each field has an array of error messages. (errors, has_errors, num_errors, clear_errors)</p>

<pre>  $form-&gt;field('title')-&gt;errors;
</pre>
<p>Compound fields also have an array of error_fields.</p> <h3>Clear form state</h3>
<p>The clear method is called at the beginning of 'process' if the form object is reused, such as when it is persistent in a Moose attribute, or in tests. If you add other attributes to your form that are set on each request, you may need to clear those yourself.</p>
<p>If you do not call the form's 'process' method on a persistent form, such as in a REST controller's non-POST method, or if you only call process when the form is posted, you will also need to call &quot;$form-&gt;clear&quot;.</p>
<p>The 'run' method which returns a result object always performs 'clear', to keep the form object clean.</p> <h3>Miscellaneous attributes</h3>
<p><i>name</i></p>
<p>The form's name. Useful for multiple forms. Used for the form element 'id'. When 'html_prefix' is set it is used to construct the field 'id' and 'name'. The default is &quot;form&quot; + a one to three digit random number. Because the HTML standards have flip-flopped on whether the HTML form element can contain a 'name' attribute, please set a name attribute using 'form_element_attr'.</p>
<p><i>init_object</i></p>
<p>An 'init_object' may be used instead of the 'item' to pre-populate the values in the form. This can be useful when populating a form from default values stored in a similar but different object than the one the form is creating. The 'init_object' should be either a hash or the same type of object that the model uses (a DBIx::Class row for the DBIC model). It can be set in a variety of ways:</p>

<pre>   my $form = MyApp::Form-&gt;new( init_object =&gt; { .... } );
   $form-&gt;process( init_object =&gt; {...}, ... );
   has '+init_object' =&gt; ( default =&gt; sub { { .... } } );
   sub init_object { my $self = shift; .... }
</pre>
<p>The method version is useful if the organization of data in your form does not map to an existing or database object in an automatic way, and you need to create a different type of object for initialization. (You might also want to do 'update_model' yourself.)</p>
<p>Also see the 'use_init_obj_over_item' and the 'use_init_obj_when_no_accessor_in_item' flags, if you want to provide both an item and an init_object, and use the values from the init_object.</p>
<p>The 'use_init_obj_when_no_accessor_in_item' flag is particularly useful when some of the fields in your form come from the database and some are process or environment type flags that are not in the database. You can provide defaults from both a database row and an 'init_object.</p>
<p><i>ctx</i></p>
<p>Place to store application context for your use in your form's methods.</p>
<p><i>language_handle</i></p>
<p>See 'language_handle' and '_build_language_handle' in HTML::FormHandler::TraitFor::I18N.</p>
<p><i>dependency</i></p>
<p>Arrayref of arrayrefs of fields. If one of a group of fields has a value, then all of the group are set to 'required'.</p>

<pre>  has '+dependency' =&gt; ( default =&gt; sub { [
     ['street', 'city', 'state', 'zip' ],] }
  );
</pre> <h3>Flags</h3>
<p><i>validated, is_valid</i></p>
<p>Flag that indicates if form has been validated. You might want to use this flag if you're doing something in between process and returning, such as setting a stash key. ('is_valid' is a synonym for this flag)</p>

<pre>   $form-&gt;process( ... );
   $c-&gt;stash-&gt;{...} = ...;
   return unless $form-&gt;validated;
</pre>
<p><i>ran_validation</i></p>
<p>Flag to indicate that validation has been run. This flag will be false when the form is initially loaded and displayed, since validation is not run until FormHandler has params to validate.</p>
<p><i>verbose, dump, peek</i></p>
<p>Flag to dump diagnostic information. See 'dump_fields' and 'dump_validated'. 'Peek' can be useful in diagnosing bugs. It will dump a brief listing of the fields and results.</p>

<pre>   $form-&gt;process( ... );
   $form-&gt;peek;
</pre>
<p><i>html_prefix</i></p>
<p>Flag to indicate that the form name is used as a prefix for fields in an HTML form. Useful for multiple forms on the same HTML page. The prefix is stripped off of the fields before creating the internal field name, and added back in when returning a parameter hash from the 'fif' method. For example, the field name in the HTML form could be &quot;book.borrower&quot;, and the field name in the FormHandler form (and the database column) would be just &quot;borrower&quot;.</p>

<pre>   has '+name' =&gt; ( default =&gt; 'book' );
   has '+html_prefix' =&gt; ( default =&gt; 1 );
</pre>
<p>Also see the Field attribute &quot;html_name&quot;, a convenience function which will return the form name + &quot;.&quot; + field full_name</p>
<p><i>is_html5</i></p>
<p>Flag to indicate the fields will render using specialized attributes for html5. Set to 0 by default.</p>
<p><i>use_defaults_over_obj</i></p>
<p>The 'normal' precedence is that if there is an accessor in the item/init_object that value is used and not the 'default'. This flag makes the defaults of higher precedence. Mainly useful if providing an empty row on create.</p>
<p><i>use_init_obj_over_item</i></p>
<p>If you are providing both an item and an init_object, and want the init_object to be used for defaults instead of the item.</p> <h3>For use in HTML</h3>
<pre>   form_element_attr - hashref for setting arbitrary HTML attributes
      set in form with: sub build_form_element_attr {...}
   form_element_class - arrayref for setting form tag class
   form_wrapper_attr - hashref for form wrapper element attributes
      set in form with: sub build_form_wrapper_attr {...}
   form_wrapper_class - arrayref for setting wrapper class
   do_form_wrapper - flag to wrap the form
   http_method - For storing 'post' or 'get'
   action - Store the form 'action' on submission. No default value.
   uuid - generates a string containing an HTML field with UUID
   form_tags - hashref of tags for use in rendering code
   widget_tags - rendering tags to be transferred to fields
</pre>
<p>Discouraged (use form_element_attr instead):</p>

<pre>   style - adds a 'style' attribute to the form tag
   enctype - Request enctype
</pre>
<p>Note that the form tag contains an 'id' attribute which is set to the form name. The standards have been flip-flopping over whether a 'name' attribute is valid. It can be set with 'form_element_attr'.</p>
<p>The rendering of the HTML attributes is done using the 'process_attrs' function and the 'element_attributes' or 'wrapper_attributes' method, which adds other attributes in for backward compatibility, and calls the 'html_attributes' hook.</p>
<p>For HTML attributes, there is a form method hook, 'html_attributes', which can be used to customize/modify/localize form &amp; field HTML attributes. Types: element, wrapper, label, form_element, form_wrapper, checkbox_label</p>

<pre>   sub html_attributes {
       my ( $self, $obj, $type, $attrs, $result ) = @_;
       # obj is either form or field
       $attr-&gt;{class} = 'label' if $type eq 'label';
       $attr-&gt;{placeholder} = $self-&gt;_localize($attr-&gt;{placeholder})
           if exists $attr-&gt;{placeholder};
       return $attr;
   }
</pre>
<p>Also see the documentation in HTML::FormHandler::Field and in HTML::FormHandler::Manual::Rendering.</p> <h2>SUPPORT</h2>
<p>IRC:</p>

<pre>  Join #formhandler on irc.perl.org
</pre>
<p>Mailing list:</p>

<pre>  http://groups.google.com/group/formhandler
</pre>
<p>Code repository:</p>

<pre>  http://github.com/gshank/html-formhandler/tree/master
</pre>
<p>Bug tracker:</p>

<pre>  https://rt.cpan.org/Dist/Display.html?Name=HTML-FormHandler
</pre> <h2>SEE ALSO</h2>
<p>HTML::FormHandler::Manual</p>
<p>HTML::FormHandler::Manual::Tutorial</p>
<p>HTML::FormHandler::Manual::Intro</p>
<p>HTML::FormHandler::Manual::Templates</p>
<p>HTML::FormHandler::Manual::Cookbook</p>
<p>HTML::FormHandler::Manual::Rendering</p>
<p>HTML::FormHandler::Manual::Reference</p>
<p>HTML::FormHandler::Field</p>
<p>HTML::FormHandler::Model::DBIC</p>
<p>HTML::FormHandler::Render::Simple</p>
<p>HTML::FormHandler::Render::Table</p>
<p>HTML::FormHandler::Moose</p> <h2>CONTRIBUTORS</h2>
<p>gshank: Gerda Shank &lt;gshank@cpan.org&gt;</p>
<p>zby: Zbigniew Lukasiak &lt;zby@cpan.org&gt;</p>
<p>t0m: Tomas Doran &lt;bobtfish@bobtfish.net&gt;</p>
<p>augensalat: Bernhard Graf &lt;augensalat@gmail.com&gt;</p>
<p>cubuanic: Oleg Kostyuk &lt;cub.uanic@gmail.com&gt;</p>
<p>rafl: Florian Ragwitz &lt;rafl@debian.org&gt;</p>
<p>mazpe: Lester Ariel Mesa</p>
<p>dew: Dan Thomas</p>
<p>koki: Klaus Ita</p>
<p>jnapiorkowski: John Napiorkowski</p>
<p>lestrrat: Daisuke Maki</p>
<p>hobbs: Andrew Rodland</p>
<p>Andy Clayton</p>
<p>boghead: Bryan Beeley</p>
<p>Csaba Hetenyi</p>
<p>Eisuke Oishi</p>
<p>Lian Wan Situ</p>
<p>Murray</p>
<p>Nick Logan</p>
<p>Vladimir Timofeev</p>
<p>diegok: Diego Kuperman</p>
<p>ijw: Ian Wells</p>
<p>amiri: Amiri Barksdale</p>
<p>ozum: Ozum Eldogan</p>
<p>lukast: Lukas Thiemeier</p>
<p>Initially based on the source code of Form::Processor by Bill Moseley</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
