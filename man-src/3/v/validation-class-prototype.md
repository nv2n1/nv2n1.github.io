---
title: "Validation::Class::Prototype(3)"
name: "validation-class-prototype"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-prototype/"
description: "Validation::Class::Prototype – Data Validation Engine for Validation::Class Classes"
---

<p>Validation::Class::Prototype – Data Validation Engine for Validation::Class Classes</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>DESCRIPTION</h2>
<p>Validation::Class::Prototype is the validation engine used by proxy via Validation::Class whose methods are aliases to the methods defined here. Please see Validation::Class::Simple for a quick introduction on how to get started.</p> <h2>ATTRIBUTES</h2> <h3>attributes</h3>
<p>The attributes attribute provides access to simple attributes registered on the the calling class. This attribute is a Validation::Class::Mapping object containing hashref objects and CANNOT be overridden.</p> <h3>builders</h3>
<p>The builders attribute provides access to coderefs registered to hook into the instantiation process of the calling class. This attribute is a Validation::Class::Listing object containing coderef objects and CANNOT be overridden.</p> <h3>configuration</h3>
<p>The configuration attribute provides the default configuration profile. This attribute is a Validation::Class::Configuration object and CANNOT be overridden.</p> <h3>directives</h3>
<p>The directives attribute provides access to defined directive objects. This attribute is a Validation::Class::Mapping object containing hashrefs and CANNOT be overridden.</p> <h3>documents</h3>
<p>The documents attribute provides access to defined document models. This attribute is a Validation::Class::Mapping object and CANNOT be overridden.</p> <h3>errors</h3>
<p>The errors attribute provides access to class-level error messages. This attribute is a Validation::Class::Errors object, may contain error messages and CANNOT be overridden.</p> <h3>events</h3>
<p>The events attribute provides access to validation events and the directives that subscribe to them. This attribute is a Validation::Class::Mapping object and CANNOT be overridden.</p> <h3>fields</h3>
<p>The fields attribute provides access to defined fields objects. This attribute is a Validation::Class::Fields object containing Validation::Class::Field objects and CANNOT be overridden.</p> <h3>filtering</h3>
<p>The filtering attribute (by default set to 'pre') controls when incoming data is filtered. Setting this attribute to 'post' will defer filtering until after validation occurs which allows any errors messages to report errors based on the unaltered data. Alternatively, setting the filtering attribute to 'off' will bypass all filtering unless explicitly defined at the field-level.</p> <h3>filters</h3>
<p>The filters attribute provides access to defined filters objects. This attribute is a Validation::Class::Mapping object containing code references and CANNOT be overridden.</p> <h3>ignore_failure</h3>
<p>The ignore_failure boolean determines whether your application will live or die upon failing to validate a self-validating method defined using the method keyword. This is on (1) by default, method validation failures will set errors and can be determined by checking the error stack using one of the error message methods. If turned off, the application will die and confess on failure.</p> <h3>ignore_intervention</h3>
<p>The ignore_intervention boolean determines whether validation will short-circuit if required fields are not present. This is off (0) by default; The logic behind this decision is that, for example, in the case of a required field, if the field was not submitted but was required, there is no need to perform additional validation. This is a type-of short-circuiting which reduces validation overhead. If you would like to emit all applicable validation errors you can enable this option.</p> <h3>ignore_unknown</h3>
<p>The ignore_unknown boolean determines whether your application will live or die upon encountering unregistered field directives during validation. This is off (0) by default, attempts to validate unknown fields WILL cause the program to die.</p> <h3>messages</h3>
<p>The messages attribute provides access to class-level error message overrides. This attribute is a Validation::Class::Mapping object containing scalar values.</p> <h3>methods</h3>
<p>The methods attribute provides access to self-validating code references. This attribute is a Validation::Class::Mapping object containing code references.</p> <h3>mixins</h3>
<p>The mixins attribute provides access to field templates. This attribute is a Validation::Class::Mapping object and CANNOT be overridden.</p>
<p>The package attribute contains the namespace of the instance object currently using this module.</p> <h3>params</h3>
<p>The params attribute provides access to input parameters. This attribute is a Validation::Class::Mapping object and CANNOT be overridden.</p> <h3>profiles</h3>
<p>The profiles attribute provides access to validation profile. This attribute is a Validation::Class::Mapping object containing hash references and CANNOT be overridden.</p> <h3>queued</h3>
<p>The queued attribute returns an arrayref of field names for validation and CANNOT be overridden. It represents a list of field names stored to be used in validation later. If the queued attribute contains a list, you can omit arguments to the validate method.</p> <h3>report_failure</h3>
<p>The report_failure boolean determines whether your application will report self-validating method failures as class-level errors. This is off (0) by default, if turned on, an error messages will be generated and set at the class-level specifying the method which failed in addition to the existing messages.</p> <h3>report_unknown</h3>
<p>The report_unknown boolean determines whether your application will report unregistered fields as class-level errors upon encountering unregistered field directives during validation. This is off (0) by default, attempts to validate unknown fields will NOT be registered as class-level variables.</p> <h3>settings</h3>
<p>The settings attribute provides access to settings specific to the associated class, not to be confused with settings which exist in the prototype's configuration. This attribute is a Validation::Class::Mapping object and CANNOT be overridden.</p> <h3>validated</h3>
<p>The validated attribute simply denotes whether the validation routine has been executed since the last normalization process (which occurs at instantiation and before validation). It's values will either be 0 (not validated), 1 (validated with errors), or 2 (validated without errors). You can simply check this attribute for truth when you need to know if validation has occurred.</p> <h2>METHODS</h2> <h3>apply_filters</h3>
<p>The apply_filters method can be used to run the currently defined parameters through the filters defined in their matching fields.</p>

<pre>    $self = $self-&gt;apply_filters;
    # apply filters to fields where filtering is set to 'post' filtering
    $self = $self-&gt;apply_filters('post');
</pre> <h3>class</h3>
<p>This method instantiated and returns the validation class specified , existing parameters and configuration options are passed to the constructor of the validation class (including the stash object). You can prevent/override arguments from being copied to the new class object by supplying the them as arguments to this method.</p>
<p>The class method is also quite handy in that it will detect parameters that are prefixed with the name of the class being fetched, and automatically create aliases on the matching rules (if any) to allow validation to occur seamlessly.</p>

<pre>    package Class;
    use Validation::Class;
    load classes =&gt; 1; # load child classes e.g. Class::*
    package main;
    my $input = Class-&gt;new(params =&gt; $params);
    my $child1  = $input-&gt;class('Child');      # loads Class::Child;
    my $child2  = $input-&gt;class('StepChild');  # loads Class::StepChild;
    my $child3  = $input-&gt;class('child');      # loads Class::Child;
    my $child4  = $input-&gt;class('step_child'); # loads Class::StepChild;
    # intelligently detecting and mapping parameters to child class
    my $params = {
        'my.name'    =&gt; 'Guy Friday',
        'child.name' =&gt; 'Guy Friday Jr.'
    };
    $input-&gt;class('child'); # child field *name* mapped to param *child.name*
    # without copying params from class
    my $child = $input-&gt;class('child', params =&gt; {});
    1;
</pre> <h3>clear_queue</h3>
<p>The clear_queue method resets the queue container, see the queue method for more information on queuing fields to be validated. The clear_queue method has yet another useful behavior in that it can assign the values of the queued parameters to the list it is passed, where the values are assigned in the same order queued.</p>

<pre>    my $self = Class-&gt;new(params =&gt; $params);
    $self-&gt;queue(qw(name +email));
    # ... additional logic
    $self-&gt;queue(qw(+login +password));
    if ($self-&gt;validate) {
        $self-&gt;clear_queue(my($name, $email));
        print &quot;Name is $name and email is $email&quot;;
    }
</pre> <h3>clone_field</h3>
<p>The clone_field method is used to create new fields (rules) from existing fields on-the-fly. This is useful when you have a variable number of parameters being validated that can share existing validation rules. Please note that cloning a field does not include copying and/or processing of any mixins on the original field to the cloned field, if desired, this must be done manually.</p>

<pre>    package Class;
    use Validation::Class;
    field 'phone' =&gt; {
        label =&gt; 'Your Phone',
        required =&gt; 1
    };
    package main;
    my $self = Class-&gt;new(params =&gt; $params);
    # clone phone rule at run-time to validate dynamically created parameters
    $self-&gt;clone_field('phone', 'phone2', { label =&gt; 'Phone A', required =&gt; 0 });
    $self-&gt;clone_field('phone', 'phone3', { label =&gt; 'Phone B', required =&gt; 0 });
    $self-&gt;clone_field('phone', 'phone4', { label =&gt; 'Phone C', required =&gt; 0 });
    $self-&gt;validate(qw/phone phone2 phone3 phone4/);
    1;
</pre> <h3>does</h3>
<p>The does method is used to determine whether the current prototype is composed using the role specified. Return true if so, false if not.</p>

<pre>    package Class;
    use Validation::Class;
    set role =&gt; 'Class::Root';
    package main;
    my $self = Class-&gt;new(params =&gt; $params);
    return 1 if $self-&gt;proto-&gt;does('Class::Root');
</pre> <h3>error_count</h3>
<p>The error_count method returns the total number of errors set at both the class and field level.</p>

<pre>    my $count = $self-&gt;error_count;
</pre> <h3>error_fields</h3>
<p>The error_fields method returns a hashref containing the names of fields which failed validation and an arrayref of error messages.</p>

<pre>    unless ($self-&gt;validate) {
        my $failed = $self-&gt;error_fields;
    }
    my $suspects = $self-&gt;error_fields('field2', 'field3');
</pre> <h3>errors_to_string</h3>
<p>The errors_to_string method stringifies the all error objects on both the class and fields using the specified delimiter (defaulting to comma-space (&quot;, &quot;)).</p>

<pre>    return $self-&gt;errors_to_string(&quot;\n&quot;);
    return $self-&gt;errors_to_string(undef, sub{ ucfirst lc shift });
    unless ($self-&gt;validate) {
        return $self-&gt;errors_to_string;
    }
</pre> <h3>get_errors</h3>
<p>The get_errors method returns a list of combined class-and-field-level errors.</p>

<pre>    # returns all errors
    my @errors = $self-&gt;get_errors;
    # filter errors by fields whose name starts with critical
    my @critical = $self-&gt;get_errors(qr/^critical/i);
    # return errors for field_a and field_b specifically
    my @specific_field_errors = $self-&gt;get_errors('field_a', 'field_b');
</pre> <h3>get_fields</h3>
<p>The get_fields method returns the list of Validation::Class::Field objects for specific fields and returns an empty list if no arguments are passed. If a field does not match the name specified it will return undefined.</p>

<pre>    my ($a, $b) = $self-&gt;get_fields('field_a', 'field_b');
</pre> <h3>get_hash</h3>
<p>The get_hash method returns a hashref consisting of all fields with their absolute values (i.e. default value or matching parameter value). If a field does not have an absolute value its value will be undefined.</p>

<pre>    my $hash = $self-&gt;get_hash;
</pre> <h3>get_params</h3>
<p>The get_params method returns the values of the parameters specified (as a list, in the order specified). This method will return a list of key/value pairs if no parameter names are passed.</p>

<pre>    if ($self-&gt;validate) {
        my ($name) = $self-&gt;get_params('name');
        my ($name, $email, $login, $password) =
            $self-&gt;get_params(qw/name email login password/);
        # you should note that if the params don't exist they will return
        # undef meaning you should check that it is defined before doing any
        # comparison checking as doing so would generate an error, e.g.
        if (defined $name) {
            if ($name eq '') {
                print 'name parameter was passed but was empty';
            }
        }
        else {
            print 'name parameter was never submitted';
        }
    }
    # alternatively ...
    my $params = $self-&gt;get_params; # return hashref of parameters
    print $params-&gt;{name};
</pre> <h3>get_values</h3>
<p>The get_values method returns the absolute value for a given field. This method executes specific logic which returns the value a field has based on a set of internal conditions. This method always returns a list, field names that do not exist are returned as undefined.</p>

<pre>    my ($value) = $self-&gt;get_values('field_name');
    # equivalent to
    my $param = $self-&gt;params-&gt;get('field_name');
    my $field = $self-&gt;fields-&gt;get('field_name');
    my $value;
    if ($field-&gt;{readonly}) {
        $value = $field-&gt;{default} || undef;
    }
    else {
        $value = $field-&gt;{value} || $param;
    }
</pre> <h3>is_valid</h3>
<p>The is_valid method returns a boolean value which is true if the last validation attempt was successful, and false if it was not (which is determined by looking for errors at the class and field levels).</p>

<pre>    return &quot;OK&quot; if $self-&gt;is_valid;
</pre> <h3>normalize</h3>
<p>The normalize method executes a set of routines that conditions the environment filtering any parameters present whose matching field has its filtering directive set to 'pre'. This method is executed automatically at instantiation and again just before each validation event.</p>

<pre>    $self-&gt;normalize;
</pre> <h3>param</h3>
<p>The param method gets/sets a single parameter by name. This method returns the value assigned or undefined if the parameter does not exist.</p>

<pre>    my $value = $self-&gt;param('name');
    $self-&gt;param($name =&gt; $value);
</pre> <h3>plugin</h3>
<p>The plugin method returns an instantiated plugin object which is passed the current prototype object. Note: This functionality is somewhat experimental.</p>

<pre>    package Class;
    use Validation::Class;
    package main;
    my $input = Class-&gt;new(params =&gt; $params);
    my $formatter = $input-&gt;plugin('telephone_format');
    # ... returns a Validation::Class::Plugin::TelephoneFormat object
</pre> <h3>queue</h3>
<p>The queue method is a convenience method used specifically to append the queued attribute allowing you to *queue* fields to be validated. This method also allows you to set fields that must always be validated.</p>

<pre>    $self-&gt;queue(qw/name login/);
    $self-&gt;queue(qw/email email2/) if $input-&gt;param('change_email');
    $self-&gt;queue(qw/login login2/) if $input-&gt;param('change_login');
</pre> <h3>reset</h3>
<p>The reset method clears all errors, fields and queued field names, both at the class and individual field levels.</p>

<pre>    $self-&gt;reset();
</pre> <h3>reset_errors</h3>
<p>The reset_errors method clears all errors, both at the class and individual field levels. This method is called automatically every time the <b>validate()</b> method is triggered.</p>

<pre>    $self-&gt;reset_errors();
</pre> <h3>reset_fields</h3>
<p>The reset_fields method set special default directives and clears all errors and field values, both at the class and individual field levels. This method is executed automatically at instantiation.</p>

<pre>    $self-&gt;reset_fields();
</pre> <h3>reset_params</h3>
<p>The reset_params method is responsible for completely removing any existing parameters and adding those specified. This method returns the class object. This method takes a list of key/value pairs or a single hashref.</p>

<pre>    $self-&gt;reset_params($new_params);
</pre> <h3>set_errors</h3>
<p>The set_errors method pushes its arguments (error messages) onto the class-level error stack and returns a count of class-level errors.</p>

<pre>    my $count = $self-&gt;set_errors('...', '...');
</pre> <h3>set_fields</h3>
<p>The set_fields method is responsible setting/overriding registered fields. This method returns the class object. This method takes a list of key/value pairs or a single hashref whose key should be a valid field name and whose value should be a hashref that is a valid field configuration object.</p>

<pre>    $self-&gt;set_fields($name =&gt; $config); # accepts hashref also
</pre> <h3>set_params</h3>
<p>The set_params method is responsible for setting/replacing parameters. This method returns the class object. This method takes a list of key/value pairs or a single hashref whose keys should match field names and whose value should be a scalar or arrayref of scalars.</p>

<pre>    $self-&gt;set_params($name =&gt; $value); # accepts a hashref also
</pre> <h3>set_value</h3>
<p>The set_value method assigns a value to the specified field's parameter unless the field is readonly. This method returns the class object.</p>

<pre>    $self-&gt;set_values($name =&gt; $value);
</pre> <h3>stash</h3>
<p>The stash method provides a container for context/instance specific information. The stash is particularly useful when custom validation routines require insight into context/instance specific operations.</p>

<pre>    package MyApp::Person;
    use Validation::Class;
    field 'email' =&gt; {
        validation =&gt; sub {
            my ($self) = @_;
            my $db = $self-&gt;stash('database');
            return 0 unless $db;
            return $db-&gt;find(...) ? 0 : 1 ; # email exists
        }
    };
    package main;
    #  store the database object for use in email validation
    $self-&gt;stash(database =&gt; $database_object);
</pre> <h3>validate</h3>
<p>The validate method (or has_valid, or validates) returns true/false depending on whether all specified fields passed validation checks. Please consider, if this method is called without any parameters, the list of fields to be validated will be assumed/deduced, making the execution strategy conditional, which may not be what you want.</p>

<pre>    use MyApp::Person;
    my $input = MyApp::Person-&gt;new(params =&gt; $params);
    # validate specific fields
    unless ($input-&gt;validate('login','password')){
        return $input-&gt;errors_to_string;
    }
    # validate fields based on a regex pattern
    unless ($input-&gt;validate(qr/^setting(\d+)?/)){
        return $input-&gt;errors_to_string;
    }
    # validate existing parameters
    # however, if no parameters exist, ...
    # validate all fields, which will return true unless a field exists
    # with a required directive
    unless ($input-&gt;validate){
        return $input-&gt;errors_to_string;
    }
    # validate all fields period, obviously
    unless ($input-&gt;validate($input-&gt;fields-&gt;keys)){
        return $input-&gt;errors_to_string;
    }
    # implicitly validate parameters which don't explicitly match a field
    my $parameter_map = {
        user =&gt; 'login',
        pass =&gt; 'password'
    };
    unless ($input-&gt;validate($parameter_map)){
        return $input-&gt;errors_to_string;
    }
</pre>
<p>Another cool trick the <b>validate()</b> method can perform is the ability to temporarily alter whether a field is required or not during validation. This functionality is often referred to as the *toggle* function.</p>
<p>This method is important when you define a field as required or non and want to change that per validation. This is done by calling the <b>validate()</b> method with a list of fields to be validated and prefixing the target fields with a plus or minus respectively as follows:</p>

<pre>    use MyApp::Person;
    my $input = MyApp::Person-&gt;new(params =&gt; $params);
    # validate specific fields, force name, email and phone to be required
    # regardless of the field directives ... and force the age, sex
    # and birthday to be optional
    my @spec = qw(+name +email +phone -age -sex -birthday);
    unless ($input-&gt;validate(@spec)){
        return $input-&gt;errors_to_string;
    }
</pre> <h3>validate_document</h3>
<p>The validate_document method (or document_validates) is used to validate the specified hierarchical data against the specified document declaration. This is extremely valuable for validating serialized messages passed between machines. This method requires two arguments, the name of the document declaration to be used, and the data to be validated which should be submitted in the form of a hashref. The following is an example of this technique:</p>

<pre>    my $boolean = $self-&gt;validate_document(foobar =&gt; $data);
</pre>
<p>Additionally, you may submit options in the form of a hashref to further control the validation process. The following is an example of this technique:</p>

<pre>    # the prune option removes non-matching parameters (nodes)
    my $boolean = $self-&gt;validate_document(foobar =&gt; $data, { prune =&gt; 1 });
</pre>
<p>Additionally, to support the validation of ad-hoc specifications, you may pass this method two hashrefs, the first being the document notation schema, and the second being the hierarchical data you wish to validate.</p> <h3>validate_method</h3>
<p>The validate_method method (or method_validates) is used to determine whether a self-validating method will be successful. It does so by validating the methods input specification. This is useful in circumstances where it is advantageous to know in-advance whether a self-validating method will pass or fail. It effectively allows you to use the methods input specification as a validation profile.</p>

<pre>    if ($self-&gt;validate_method('password_change')) {
        # password_change will pass validation
        if ($self-&gt;password_change) {
            # password_change executed
        }
    }
</pre> <h3>validate_profile</h3>
<p>The validate_profile method (or profile_validates) executes a stored validation profile, it requires a profile name and can be passed additional parameters which get forwarded into the profile routine in the order received.</p>

<pre>    unless ($self-&gt;validate_profile('password_change')) {
        print $self-&gt;errors_to_string;
    }
    unless ($self-&gt;validate_profile('email_change', $dbi_handle)) {
        print $self-&gt;errors_to_string;
    }
</pre> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
