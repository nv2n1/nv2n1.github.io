---
title: "HTML::FormHandler::Manual::Cookbook(3)"
name: "html-formhandler-manual-cookbook"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-cookbook/"
description: "HTML::FormHandler::Manual::Cookbook – FormHandler use recipes"
---

<p>HTML::FormHandler::Manual::Cookbook – FormHandler use recipes</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>Collection of use recipes for HTML::FormHandler</p><h3>No form file, no template file...</h3><p>I had to create a tiny little form this week for admins to enter a comment, and it seemed silly to have to create a form file and a template file. I remembered that you can set the TT 'template' to a string reference and not use a template at all, which is nice when FormHandler will create the form HTML for you anyway.</p><pre><code>    sub comment : Chained('base_sub') PathPart('comment') Args(0) {
        my ( $self, $c ) = @_;
        my $form = HTML::FormHandler-&gt;new( field_list =&gt;
            [ comment =&gt; { type =&gt; 'Text', size =&gt; 60 },
              submit =&gt; {type =&gt; 'Submit'} ] );
        $form-&gt;process($c-&gt;req-&gt;params);
        if ( $form-&gt;validated ) {
            $self-&gt;admin_log( $c, "Admin::Queue", "admin comment",
                  $form-&gt;field('comment')-&gt;value );
            $c-&gt;flash( message =&gt; 'Comment added' );
            $c-&gt;res-&gt;redirect( $c-&gt;stash-&gt;{urilist}-&gt;{view} );
        }
        my $rendered_form = $form-&gt;render;
        $c-&gt;stash( template =&gt; \$rendered_form );
    }</code></pre><p>This creates the form on the fly with a comment field and a submit button, renders it using the default TT wrappers, then logs the comment. No other files at all....</p><p>FormHandler isn't really necessary for validation here, but it does make it possible to have a simple, standalone method.</p><h3>Dynamically change the active fields</h3><p>A common use case is for forms with some fields that should be displayed in some circumstances and not in others. There are a number of ways to do this. One way is to use the 'field_list' method:</p><pre><code>   sub field_list {
      my $self = shift;
      my @fields;
      &lt;build list of fields&gt;
      return \@fields;
   }
This only happens at form construction time, however. Another method that works is to define all of the possible fields in your form, and mark some of them 'inactive';
   package MyApp::Variable::Form;
   use HTML::FormHandler::Moose;
   extends 'HTML::FormHandler';
   has_field 'foo';
   has_field 'bar' =&gt; ( inactive =&gt; 1 );
   1;</code></pre><p>Set to 'active' or 'inactive' on the 'process' call:</p><pre><code>   $form-&gt;process( params =&gt; $params, active =&gt; ['foo', 'bar'] );
   ...
   $form-&gt;process( params =&gt; $params, inactive =&gt; ['bar'] );</code></pre><p>If you need to check some other state to determine whether or not a field should be active, you can do that using a Moose method modifier on 'set_active':</p><pre><code>   before 'set_active' =&gt; sub {
      my $self = shift;
      $self-&gt;active(['foo', bar']) if ( &lt;some_condition&gt; );
   };</code></pre><p>Fields set to active/inactive on the 'process' call are automatically set back to inactive when the form is cleared, so there's no need to reset.</p><p>If you want the fields activated for the life of an object, set active on new:</p><pre><code>    my $form = MyApp::Form::User-&gt;new( active =&gt; ['opt_in', 'active']);</code></pre><h3>Add custom attributes to FormHandler fields</h3><p>If you want to add custom attributes to the FormHandler fields but don't want to subclass all the fields, you can apply a role containing the new attributes to an HTML::FormHandler::Field in your form.</p><p>Use 'traits' on the individual fields to apply a role to field instances. Use the form attribute 'field_traits' to apply a role to all field instances in the form.</p><pre><code>    package MyApp::Form::Test;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
    has_field 'foo' =&gt; ( traits =&gt; ['MyApp::TraitFor::Test'] );
    has '+field_traits' =&gt; ( default =&gt; sub { ['Some::Trait', 'Another::Trait'] } );</code></pre><p>Or set the traits on new:</p><pre><code>    my $form = MyApp::Form::User-&gt;new( field_traits =&gt; ['MyApp::TraitFor::Test'] );
    my $form = MyApp::Form::User-&gt;new(
             field_list =&gt; [ '+foo' =&gt; { traits =&gt; [...] } ]);</code></pre><p>To apply the role to a field base class, use 'apply_traits' on that class:</p><pre><code>    HTML::FormHandler::Field-&gt;apply_traits( 'Some::Test' );
    HTML::FormHandler::Field::Text-&gt;apply_traits( 'Another::Trait' );</code></pre><h3>Select lists</h3><p>If you want to set the default value of a select field to 0, you can just use 'default' on the field:</p><pre><code>   has_field 'license' =&gt; ( default =&gt; 0 );</code></pre><p>If there is logic involved, you can use a 'default_&lt;field_name&gt;' method:</p><pre><code>   sub default_license {
      my ( $self, $field, $item ) = @_;
      return 0 unless $item &amp;&amp; $item-&gt;license_id;
      return $item-&gt;license_id;
   }</code></pre><p>If the table defining the choices for a select list doesn't include a 'no choice' choice, you can set 'empty_select' in your field if you are using FormHandler rendering:</p><pre><code>   has_field 'subject_class' =&gt; ( type =&gt; 'Select',
      empty_select =&gt; '--- Choose Subject Class ---' );</code></pre><p>Or you can do in a template:</p><pre><code>   [% f = form.field('subject_class') %]
   &lt;select id="select_sc" name="[% f.name %]"&gt;
     &lt;option value=""&gt;--- Choose Subject Class---&lt;/option&gt;
     [% FOR option IN f.options %]
       &lt;option value="[% option.value %]"
          [% IF option.value == f.fif %]selected="selected"[% END %]&gt;
          [% option.label | html %]&lt;/option&gt;
     [% END %]
   &lt;/select&gt;</code></pre><p>You can create a custom select list in an 'options_' method:</p><pre><code>   sub options_country {
      my $self = shift;
      return unless $self-&gt;schema;
      my @rows =
         $self-&gt;schema-&gt;resultset( 'Country' )-&gt;
            search( {}, { order_by =&gt; ['rank', 'country_name'] } )-&gt;all;
      return [ map { $_-&gt;digraph, $_-&gt;country_name } @rows ];
   }</code></pre><h3>The database and FormHandler forms</h3><p>If you have to process the input data before saving to the database, and this is something that would be useful in other places besides your form, you should do that processing in the DBIx::Class result class.</p><p>If the pre-processing is only relevant to HTML form input, you might want to do it in the form by setting a flag to prevent database updates, performing the pre-processing, and then updating the database yourself.</p><pre><code>   has_field 'my_complex_field' =&gt; ( type =&gt; 'Text', noupdate =&gt; 1 );</code></pre><p>The 'noupdate' flag is set in order to skip an attempt to update the database for this field (it would not be necessary if the field doesn't actually exist in the database...). You can process the input for the non-updatable field field in a number of different places, depending on what is most logical. Some of the choices are:</p><pre><code>   1) validate (for the form or field)
   2) validate_model
   3) update_model</code></pre><p>When the field is flagged 'writeonly', the value from the database will not be used to fill in the form (put in the "$form-&gt;fif" hash, or the field "$field-&gt;fif"), but a value entered in the form WILL be used to update the database.</p><p>If you want to enter fields from an additional table that is related to this one in a 'single' relationship, you can use the DBIx::Class 'proxy' feature to create accessors for those fields.</p><h3>Set up form base classes or roles for your application</h3><p>You can add whatever attributes you want to your form classes. Maybe you want to save a title, or a particular navigation widget. You could even save bits of text, or retrieve them from the database.</p><pre><code>   package MyApp::Form::Base;
   use Moose;
   extends 'HTML::FormHandler::Model::DBIC';
   has 'title' =&gt; ( isa =&gt; 'Str', is =&gt; 'rw' );
   has 'nav_bar' =&gt; ( isa =&gt; 'Str', is =&gt; 'rw' );
   has_block 'reg_header' =&gt; ( tag =&gt; 'fieldset', label =&gt; 'Registration form',
       content =&gt; 'We take your membership seriously...' );
   sub summary {
      my $self = shift;
      my $schema = $self-&gt;schema;
      my $text = $schema-&gt;resultset('Summary')-&gt;find( ... )-&gt;text;
      return $text;
   }
   1;</code></pre><p>Then:</p><pre><code>   package MyApp::Form::Whatsup;
   use Moose;
   extends 'MyApp::Form::Base';
   has '+title' =&gt; ( default =&gt; 'This page is an example of what to expect...' );
   has '+nav_bar' =&gt; ( default =&gt; ... );
   ...
   1;</code></pre><p>And in the template:</p><pre><code>   &lt;h1&gt;[% form.title %]&lt;/h1&gt;
   [% form.nav_bar %]
   [% form.block('reg_header')-&gt;render %]
   &lt;p&gt;&lt;b&gt;Summary: &lt;/b&gt;[% form.summary %]&lt;/p&gt;</code></pre><p>Or you can make these customizations Moose roles.</p><pre><code>   package MyApp::Form::Role::Base;
   use Moose::Role;
   ...
   package MyApp::Form::Whatsup;
   use Moose;
   with 'MyApp::Form::Role::Base';
   ...</code></pre><h3>Split up your forms into reusable pieces</h3><p>An address field:</p><pre><code>   package Form::Field::Address;
   use HTML::FormHandler::Moose;
   extends 'HTML::FormHandler::Field::Compound';
   has_field 'street';
   has_field 'city';
   has_field 'state' =&gt; ( type =&gt; 'Select', options_method =&gt; \&amp;options_state );
   has_field 'zip' =&gt; ( type =&gt; '+Zip' );
   sub options_state {
     ...
   }
   no HTML::FormHandler::Moose;
   1;</code></pre><p>A person form that includes an address field:</p><pre><code>   package Form::Person;
   use HTML::FormHandler::Moose;
   extends 'HTML::FormHandler';
   has '+widget_name_space' =&gt; ( default =&gt; sub {['Form::Field']} );
   has_field 'name';
   has_field 'telephone';
   has_field 'email' =&gt; ( type =&gt; 'Email' );
   has_field 'address' =&gt; ( type =&gt; 'Address' );
   sub validate_name {
    ....
   }
   no HTML::FormHandler::Moose;
   1;
Or you can use roles;
   package Form::Role::Address;
   use HTML::FormHandler::Moose::Role;
   has_field 'street';
   has_field 'city';
   has_field 'state' =&gt; ( type =&gt; 'Select' );
   has_field 'zip' =&gt; ( type =&gt; '+Zip' );
   sub options_state {
     ...
   }
   no HTML::FormHandler::Moose::Role;
   1;</code></pre><p>You could make roles that are collections of validations:</p><pre><code>   package Form::Role::Member;
   use Moose::Role;
   sub check_zip {
      ...
   }
   sub check_email {
      ...
   }
   1;</code></pre><p>And if the validations apply to fields with different names, specify the 'validate_method' on the fields:</p><pre><code>   with 'Form::Role::Member';
   has_field 'zip' =&gt; ( type =&gt; 'Integer', validate_method =&gt; \&amp;check_zip );</code></pre><h3>Access a user record in the form</h3><p>You might need the user_id to create specialized select lists, or do other form processing. Add a user_id attribute to your form:</p><pre><code>  has 'user_id' =&gt; ( isa =&gt; 'Int', is =&gt; 'rw' );</code></pre><p>Then pass it in when you process the form:</p><pre><code>  $form-&gt;process( item =&gt; $item, params =&gt; $c-&gt;req-&gt;parameters, user_id =&gt; $c-&gt;user-&gt;user_id );</code></pre><h3>Handle extra database fields</h3><p>If there is another database field that needs to be updated when a row is created, add an attribute to the form, and then process it with " before 'update_model' ".</p><p>In the form:</p><pre><code>    has 'hostname' =&gt; ( isa =&gt; 'Int', is =&gt; 'rw' );
    before 'update_model' =&gt; sub {
       my $self = shift;
       $self-&gt;item-&gt;hostname( $self-&gt;hostname );
    };</code></pre><p>Then just use an additional parameter when you create/process your form:</p><pre><code>    $form-&gt;process( item =&gt; $item, params =&gt; $params, hostname =&gt; $c-&gt;req-&gt;host );
Some kinds of DB relationships need to have primary keys which might be more easily set in the update_model method;
    sub update_model {
        my $self = shift;
        my $values = $self-&gt;values;
        $values-&gt;{some_field}-&gt;{some_key} = 'some_value';
        $self-&gt;_set_value($values);
        $self-&gt;next::method;
    }</code></pre><p>If you need to access a database field in order to create the value for a form field you can use a " default_* " method.</p><pre><code>    sub default_myformfield {
        my ($self, $field, $item) = @_;
        return unless defined $item;
        my $databasefield =  $item-&gt;databasefield;
        my $value = ... # do stuff
        return $value;
    }</code></pre><h3>Additional changes to the database</h3><p>If you want to do additional database updates besides the ones that FormHandler does for you, the best solution would generally be to add the functionality to your result source or resultset classes, but if you want to do additional updates in a form you should use an 'around' method modifier and a transaction:</p><pre><code>  around 'update_model' =&gt; sub {
      my $orig = shift;
      my $self = shift;
      my $item = $self-&gt;item;
      $self-&gt;schema-&gt;txn_do( sub {
          $self-&gt;$orig(@_);
          &lt;perform additional updates&gt;
      });
  };</code></pre><h3>Doing cross validation in roles</h3><p>In a role that handles a number of different fields, you may want to perform cross validation after the individual fields are validated. In the form you could use the 'validate' method, but that doesn't help if you want to keep the functionality packaged in a role. Instead you can use the 'after' method modifier on the 'validate' method:</p><pre><code>   package MyApp::Form::Roles::DateFromTo;
   use HTML::FormHandler::Moose::Role;
   has_field 'date_from' =&gt; ( type =&gt; 'Date' );
   has_field 'date_to'   =&gt; ( type =&gt; 'Date' );
   after 'validate' =&gt; sub {
      my $self = shift;
      $self-&gt;field('date_from')-&gt;add_error('From date must be before To date')
         if $self-&gt;field('date_from')-&gt;value gt $self-&gt;field('date_to')-&gt;value;
   };</code></pre><h3>Changing required flag</h3><p>Sometimes a field is required in one situation and not required in another. You can use a method modifier before 'validate_form':</p><pre><code>   before 'validate_form' =&gt; sub {
      my $self = shift;
      my $required = 0;
      $required = 1
         if( $self-&gt;params-&gt;{field_name} eq 'something' );
      $self-&gt;field('some_field')-&gt;required($required);
   };</code></pre><p>This happens before the fields contain input or values, so you would need to look at the param value. If you need the validated value, it might be better to do these sort of checks in the form's 'validate' routine.</p><pre><code>   sub validate {
      my $self = shift;
      $self-&gt;field('dependent_field')-&gt;add_error("Field is required")
          if( $self-&gt;field('some_field')-&gt;value eq 'something' &amp;&amp;
              !$self-&gt;field('dependent_field')-&gt;has_value);
   }</code></pre><p>In a Moose role you would need to use a method modifier instead.</p><pre><code>   after 'validate' =&gt; sub { ... };</code></pre><p>Don't forget the dependency list, which is used for cases where if any of one of a group of fields has a value, all of the fields are required.</p><h3>Supply an external coderef for validation</h3><p>There are situations in which you need to use a subroutine for validation which is not logically part of the form. It's possible to pass in a context or other sort of pointer and call the routine in the form's validation routine, but that makes the architecture muddy and is not a clear separation of concerns.</p><pre><code>This is an example of how to supply a coderef when constructing the form that performs validation and can be used to set an appropriate error using Moose::Meta::Attribute::Native::Trait::Code. (Thanks to Florian Ragwitz for this excellent idea...)</code></pre><p>Here's the form:</p><pre><code>    package SignupForm;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
    has check_name_availability =&gt; (
        traits   =&gt; ['Code'],
        isa      =&gt; 'CodeRef',
        required =&gt; 1,
        handles  =&gt; { name_available =&gt; 'execute', },
    );
    has_field 'name';
    has_field 'email';
    sub validate {
        my $self = shift;
        my $name = $self-&gt;value-&gt;{name};
        if ( defined $name &amp;&amp; length $name &amp;&amp; !$self-&gt;name_available($name) ) {
            $self-&gt;field('name')-&gt;add_error('That name is taken already');
        }
    }
    1;</code></pre><p>And here's where the coderef is passed in to the form.</p><pre><code>    package MyApp::Signup;
    use Moose;
    has 'form' =&gt; ( is =&gt; 'ro', builder =&gt; 'build_form' );
    sub build_form {
        my $self = shift;
        return SignupForm-&gt;new(
            {
                check_name_availability =&gt; sub {
                    my $name = shift;
                    return $self-&gt;username_available($name);
                },
            }
        );
    }
    sub username_available {
        my ( $self, $name ) = @_;
        # perform some sort of username availability checks
    }
    1;</code></pre><h3>Example of a form with custom database interface</h3><p>The default DBIC model requires that the form structure match the database structure. If that doesn't work - you need to present the form in a different way - you may need to fudge it by creating your own 'init_object' and doing the database updates in the 'update_model' method.</p><p>Here is a working example for a 'family' object (equivalent to a 'user' record') that has a relationship to permission type roles in a relationship 'user_roles'.</p><pre><code>    package My::Form::AdminRoles;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
    has 'schema' =&gt; ( is =&gt; 'ro', required =&gt; 1 );  # Note 1
    has '+widget_wrapper' =&gt; ( default =&gt; 'None' ); # Note 2
    has_field 'admin_roles' =&gt; ( type =&gt; 'Repeatable' ); # Note 3
    has_field 'admin_roles.family'    =&gt; ( type =&gt; 'Hidden' ); # Note 4
    has_field 'admin_roles.family_id' =&gt; ( type =&gt; 'PrimaryKey' ); # Note 5
    has_field 'admin_roles.admin_flag' =&gt; ( type =&gt; 'Boolean', label =&gt; 'Admin' );
    # Note 6
    sub init_object {
        my $self = shift;
        my @is_admin;
        my @is_not_admin;
        my $active_families = $self-&gt;schema-&gt;resultset('Family')-&gt;search( { active =&gt; 1 } );
        while ( my $fam = $active_families-&gt;next ) {
            my $admin_flag =
                 $fam-&gt;search_related('user_roles', { role_id =&gt; 2 } )-&gt;count &gt; 0 ? 1 : 0;
            my $family_name = $fam-&gt;name1 . ", " . $fam-&gt;name2;
            my $elem =  { family =&gt; $family_name, family_id =&gt; $fam-&gt;family_id,
                 admin_flag =&gt; $admin_flag };
            if( $admin_flag ) {
                push @is_admin, $elem;
            }
            else {
                push @is_not_admin, $elem;
            }
        }
        # Note 7
        # sort into admin flag first, then family_name
        @is_admin = sort { $a-&gt;{family} cmp $b-&gt;{family} } @is_admin;
        @is_not_admin = sort { $a-&gt;{family} cmp $b-&gt;{family} } @is_not_admin;
        return { admin_roles =&gt; [@is_admin, @is_not_admin] };
    }
    # Note 8
    sub update_model {
        my $self = shift;
        my $families = $self-&gt;schema-&gt;resultset('Family');
        my $family_roles = $self-&gt;value-&gt;{admin_roles};
        foreach my $elem ( @{$family_roles} ) {
            my $fam = $families-&gt;find( $elem-&gt;{family_id} );
            my $has_admin_flag = $fam-&gt;search_related('user_roles', { role_id =&gt; 2 } )-&gt;count &gt; 0;
            if( $elem-&gt;{admin_flag} == 1 &amp;&amp; !$has_admin_flag ) {
                $fam-&gt;create_related('user_roles', { role_id =&gt; 2 } );
            }
            elsif( $elem-&gt;{admin_flag} == 0 &amp;&amp; $has_admin_flag ) {
                $fam-&gt;delete_related('user_roles', { role_id =&gt; 2 } );
            }
        }
    }</code></pre><p>Note 1: This form creates its own 'schema' attribute. You could inherit from HTML::FormHandler::Model::DBIC, but you won't be using its update code, so it wouldn't add much.</p><p>Note 2: The form will be displayed with a template that uses 'bare' form input fields, so 'widget_wrapper' is set to 'None' to skip wrapping the form inputs with divs or table elements.</p><p>Note 3: This form consists of an array of elements, so there will be a single Repeatable form field with subfields. If you wanted to use automatic rendering, you would also need to create a 'submit' field, but in this case it will just be done in the template.</p><p>Note 4: This field is actually going to be used for display purposes only, but it's a hidden field because otherwise the information would be lost when displaying the form from parameters. For this case there is no real 'validation' so it might not be necessary, but it would be required if the form needed to be re-displayed with error messages.</p><p>Note 5: The 'family_id' is the primary key field, necessary for updating the correct records.</p><p>Note 6: 'init_object' method: This is where the initial object is created, which takes the place of a database row for form creation.</p><p>Note 7: The entries with the admin flag turned on are sorted into the beginning of the list. This is entirely a user interface choice.</p><p>Note 8: 'update_model' method: This is where the database updates are performed.</p><p>The Template Toolkit template for this form:</p><pre><code>    &lt;h1&gt;Update admin status for members&lt;/h1&gt;
    &lt;form name="adminroles" method="POST" action="[% c.uri_for('admin_roles') %]"&gt;
      &lt;input class="submit" name="submit" value="Save" type="submit"&gt;
    &lt;table border="1"&gt;
      &lt;th&gt;Family&lt;/th&gt;&lt;th&gt;Admin&lt;/th&gt;
      [% FOREACH f IN form.field('admin_roles').sorted_fields %]
         &lt;tr&gt;
         &lt;td&gt;&lt;b&gt;[% f.field('family').fif %]&lt;/b&gt;[% f.field('family').render %]
         [% f.field('family_id').render %]&lt;/td&gt;&lt;td&gt; [% f.field('admin_flag').render %]&lt;/td&gt;
         &lt;/tr&gt;
      [% END %]
    &lt;/table&gt;
      &lt;input class="submit" name="submit" value="Save" type="submit"&gt;
    &lt;/form</code></pre><p>The form is rendered in a simple table, with each field rendered using the automatically installed rendering widgets with no wrapper (widget_wrapper =&gt; 'None'). There are two hidden fields here, so what is actually seen is two columns, one with the user (family) name, the other with a checkbox showing whether the user has admin status. Notice that the 'family' field information is rendered twice: once as a hidden field that will allow it to be preserved in params, once as a label.</p><p>The Catalyst controller action to execute the form:</p><pre><code>    sub admin_roles : Local {
        my ( $self, $c ) = @_;
        my $schema = $c-&gt;model('DB')-&gt;schema;
        my $form = My::Form::AdminRoles-&gt;new( schema =&gt; $schema );
        $form-&gt;process( params =&gt; $c-&gt;req-&gt;params );
        # re-process if form validated to reload from db and re-sort
        $form-&gt;process( params =&gt; {}) if $form-&gt;validated;
        $c-&gt;stash( form =&gt; $form, template =&gt; 'admin/admin_roles.tt' );
        return;
    }</code></pre><p>Rather than redirect to some other page after saving the form, the form is redisplayed. If the form has been validated (i.e. the 'update_model' method has been run), the 'process' call is run again in order to re-sort the displayed list with admin users at the top. That could have also been done in the 'update_model' method.</p><h3>A form that takes a resultset, with custom update_model</h3><p>For updating a Repeatable field that is filled from a Resultset, and not a relationship on a single row. Creates a 'resultset' attribute to pass in a resultset. Massages the data into an array that's pointed to by an 'employers' hash key, and does the reverse in the 'update_model' method. Yes, it's a kludge, but it could be worse. If you want to implement a more general solution, patches welcome.</p><pre><code>    package Test::Resultset;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler::Model::DBIC';
    has '+item_class' =&gt; ( default =&gt; 'Employer' );
    has 'resultset' =&gt; ( isa =&gt; 'DBIx::Class::ResultSet', is =&gt; 'rw',
            trigger =&gt; sub { shift-&gt;set_resultset(@_) } );
    sub set_resultset {
        my ( $self, $resultset ) = @_;
        $self-&gt;schema( $resultset-&gt;result_source-&gt;schema );
    }
    sub init_object {
        my $self = shift;
        my $rows = [$self-&gt;resultset-&gt;all];
        return { employers =&gt; $rows };
    }
    has_field 'employers' =&gt; ( type =&gt; 'Repeatable' );
    has_field 'employers.employer_id' =&gt; ( type =&gt; 'PrimaryKey' );
    has_field 'employers.name';
    has_field 'employers.category';
    has_field 'employers.country';
    sub update_model {
        my $self = shift;
        my $values = $self-&gt;values-&gt;{employers};
        foreach my $row (@$values) {
            delete $row-&gt;{employer_id} unless defined $row-&gt;{employer_id};
            $self-&gt;resultset-&gt;update_or_create( $row );
        }
    }</code></pre><h3>Server-provided dynamic value for field</h3><p>There are many different ways to provide values for fields. Default values can be statically provided in the form with the 'default' attribute on the field, with a default_&lt;field_name&gt; method in the form, with an init_object/item, and with 'default_over_obj' if you have both an item/init_object and want to provide a default.</p><pre><code>    has_field 'foo' =&gt; ( default =&gt; 'my_default' );
    has_field 'foo' =&gt; ( default_over_obj =&gt; 'my_default' );
    sub default_foo { 'my_default' }
    ..
    $form-&gt;process( init_object =&gt; { foo =&gt; 'my_default } );
    $form-&gt;process( item =&gt; &lt;object with $obj-&gt;foo method to provide default&gt; );</code></pre><p>If you want to change the default for the field at run time, there are a number of options.</p><p>You can set the value in the init_object or item before doing process:</p><pre><code>    my $foo_value = 'some calculated value';
    $form-&gt;process( init_object =&gt; { foo =&gt; $foo_value } );</code></pre><p>You can use 'update_field_list' or 'defaults' on the 'process' call:</p><pre><code>    $form-&gt;process( update_field_list =&gt; { foo =&gt; { default =&gt; $foo_value } } );
    -- or --
    $form-&gt;process( defaults =&gt; { foo =&gt; $foo_value } );</code></pre><p>You can set a Moose attribute in the form class, and set the default in a default_&lt;field_name&gt; method:</p><pre><code>    package My::Form;
    use HTML::FormHandler::Moose;
    extends 'HTML::Formhandler';
    has 'form_id' =&gt; ( isa =&gt; 'Str', is =&gt; 'rw' );
    has_field 'foo';
    sub default_foo {
        my $self = shift;
        return $self-&gt;form_id;
    }
    ....
    $form-&gt;process( form_id =&gt; 'my_form', params =&gt; $params );</code></pre><p>You can set a Moose attribute in the form class and set it in an update_fields method:</p><pre><code>    sub update_fields {
        my $self = shift;
        $self-&gt;field('foo')-&gt;default('my_form');
    }</code></pre><h3>Static form, dynamic field IDs</h3><p>The problem: you have a form that will be used in multiple places on a page, but you want to use a static form instead of doing 'new' for each. You can pass a form name in on the process call and use 'html_prefix' in the form:</p><pre><code>   $form-&gt;process( name =&gt; '...', params =&gt; {} );</code></pre><p>But the field 'id' attribute has already been constructed and doesn't change.</p><p>Solution: apply a role to the base field class to replace the 'id' getter for the 'id' attribute with a method which constructs the 'id' dynamically. Since the role is being applied to the base field class, you can't just use 'sub id', because the 'id' method defined by the 'id' attribute has precedence. So create an 'around' method modifier that replaces it in the role.</p><pre><code>    package My::DynamicFieldId;
    use Moose::Role;
    around 'id' =&gt; sub {
        my $orig = shift;
        my $self = shift;
        my $form_name = $self-&gt;form-&gt;name;
        return $form_name . "." . $self-&gt;full_name;
    };
    package My::CustomIdForm;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
    has '+html_prefix' =&gt; ( default =&gt; 1 );
    has '+field_traits' =&gt; ( default =&gt; sub { ['My::DynamicFieldId'] } );
    has_field 'foo';
    has_field 'bar';</code></pre><h3>Create different field IDs</h3><p>Use 'build_id_method' to give your fields a different format 'id':</p><pre><code>    package MyApp::CustomId;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
    has '+update_field_list' =&gt; ( default =&gt;
        sub { { all =&gt; { build_id_method =&gt; \&amp;custom_id } } } );
    has_field 'foo' =&gt; ( type =&gt; 'Compound' );
    has_field 'foo.one';
    has_field 'foo.two';
    has_field 'foo.three';
    sub custom_id {
        my $self = shift;
        my $full_name = $self-&gt;full_name;
        $full_name =~ s/\./_/g;
        return $full_name;
    }</code></pre><p>The above method provides IDs of "foo_two" and "foo_three" instead of "foo.two" and "foo.three".</p><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
