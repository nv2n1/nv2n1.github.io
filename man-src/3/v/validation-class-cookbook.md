---
title: "Validation::Class::Cookbook(3)"
name: "validation-class-cookbook"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-cookbook/"
description: "Validation::Class::Cookbook – Recipes for Validation::Class"
---

<p>Validation::Class::Cookbook – Recipes for Validation::Class</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>GUIDED TOUR</h2>
<p>The instructions contained in this documentation are also relevant for configuring any class derived from Validation::Class. The validation logic that follows is not specific to a particular use-case.</p> <h3>Parameter Handling</h3>
<p>There are three ways to declare parameters you wish to have validated. The first and most common approach is to supply the target parameters to the validation class constructor:</p>

<pre>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(params =&gt; $params);
</pre>
<p>All input parameters are wrapped by the Validation::Class::Params container which provides generic functionality for managing hashes. Additionally you can declare parameters by using the params object directly:</p>

<pre>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new;
    $rules-&gt;params-&gt;clear;
    $rules-&gt;params-&gt;add(user =&gt; 'admin', pass =&gt; 's3cret');
    printf &quot;%s parameters were submitted&quot;, $rules-&gt;params-&gt;count;
</pre>
<p>Finally, any parameter which has corresponding validation rules that has been declared in a validation class derived from Validation::Class will have an accessor which can be used directly or as an argument to the constructor:</p>

<pre>    package MyApp::Person;
    use Validation::Class;
    field 'name' =&gt; {
        required =&gt; 1
    };
    package main;
    my $rules = MyApp::Person-&gt;new(name =&gt; 'Egon Spangler');
    $rules-&gt;name('Egon Spengler');
</pre> <h3>Validation Rules</h3>
<p>Validation::Class comes with a complete standard set of validation rules which allows you to easily describe the constraints and operations that need to be performed per parameter.</p>
<p>Validation rules are referred to as <i>fields</i>, fields are named after the parameters they expect to be matched against. A field is also a hashref whose keys are called directives which correspond with the names of classes in the directives namespace, and whose values are arguments which control how directives carry-out their operations.</p>

<pre>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new;
    $rules-&gt;fields-&gt;clear;
    $rules-&gt;fields-&gt;add(name =&gt; { required =&gt; 1, max_length =&gt; 255 });
</pre>
<p>Fields can be specified as an argument to the class constructor, or managed directly using the Validation::Class::Fields container. Every field is wrapped by the Validation::Class::Field container which provides accessors for all core directives. Directives can be found under the directives namespace, e.g. the required directive refers to Validation::Class::Directive::Required. Please see Validation::Class::Directives for a list of all core directives.</p> <h3>Flow Control</h3>
<p>A good data validation tool is not simply checking input against constraints, its also providing a means to easily handle different and often complex data input scenarios.</p>
<p>The queue method allows you to designate and defer fields to be validated. It also allows you to set fields that must be validated regardless of what has been passed to the validate method. Additionally it allows you to conditionally specify constraints:</p>

<pre>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new;
    $rules-&gt;queue('name'); # always validate the name parameter
    $rules-&gt;queue('email', 'email2') if $rules-&gt;param('change_email');
    $rules-&gt;queue('login', 'login2') if $rules-&gt;param('change_login');
    # validate name
    # validate email and email confirmation if change_email is true
    # validate login and login confirmation if change_login is true
    $rules-&gt;validate('password'); # additionally, validate password
    $rules-&gt;clear_queue;          # reset the queue when finished
</pre>
<p>Akin to the queue method is the stash method. At-times it is necessary to break out of the box in order to design constraints that fit your particular use-case. The stash method allows you to share arbitrary objects with routines used by validation classes.</p>

<pre>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new;
    $rules-&gt;fields-&gt;add(
        email =&gt; {
            # email validation relies on a stashed object
            validation =&gt; sub {
                my ($self, $field, $params) = @_;
                return 0 if ! my $dbo = $self-&gt;stash('dbo');
                return 0 if ! $dbo-&gt;email_exists($field-&gt;value);
                return 1;
            }
        }
    );
    # elsewhere in the program
    $rules-&gt;stash(dbo =&gt; $database_object); # stash the database object
</pre> <h3>Error Handling</h3>
<p>When validation fails, and it will, you need to be able to report what failed and why. Validation::Class give you complete control over error handling and messages. Errors can exist at the field-level and class-level (errors not specific to a particular field). All errors are wrapped in a Validation::Class::Errors container.</p>

<pre>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new;
    # print a comma separated list of class and field errors
    print $rules-&gt;errors_to_string unless $rules-&gt;validate;
    # print a newline separated list of class and field errors
    print $rules-&gt;errors_to_string(&quot;\n&quot;) unless $rules-&gt;validate;
    # print a comma separated list of class and upper-cased field errors
    print $rules-&gt;errors_to_string(undef, sub{ ucfirst lc shift })
    # print total number of errors at the class and field levels
    print &quot;Found %s errors&quot;, $rules-&gt;error_count;
    # return a hashref of fields with errors
    my $errors = $rules-&gt;error_fields;
    # get errors for specific fields only
    my @errors = $rules-&gt;get_errors('email', 'login');
</pre> <h3>Input Filtering</h3>
<p>Filtering data is one fringe benefits of a good data validation framework. The process is also known as scrubbing or sanitizing data. The process ensures that the data being passed to the business logic will be clean and consistent.</p>
<p>Filtering data is not as simple and straight-forward as it may seem which is why it is necessary to think-through your applications interactions before implementation.</p>
<p>Filtering is the process of applying transformations to the incoming data. The problem with filtering is that it permanently alters the data input and in the event of a failure could report inconsistent error messages:</p>

<pre>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new;
    $rules-&gt;fields-&gt;add(
        # even if the input is submitted as lowercase it will fail
        # the filter is run as a pre-process by default
        username =&gt; {
            filters =&gt; ['uppercase'],
            validation =&gt; sub {
                return 0 if $_[1]-&gt;value =~ /[A-Z]/;
                return 1;
            }
        }
    );
</pre>
<p>When designing a system to filter data, it is always necessary to differentiate pre-processing filters from post-processing filters. Validation::Class provides a filtering directive which designates certain fields to run filters in post-processing:</p>

<pre>    $rules-&gt;fields-&gt;add(
        # if the input is submitted as lowercase it will pass
        username =&gt; {
            filters =&gt; ['uppercase'],
            filtering =&gt; 'post',
            validation =&gt; sub {
                return 0 if $_[1]-&gt;value =~ /[A-Z]/;
                return 1;
            }
        }
    );
</pre> <h3>Handling Failures</h3>
<p>A data validation framework exists to handle failures, it is its main function and purpose, in-fact, the difference between a validation framework and a type-constraint system is how it responds to errors.</p>
<p>When a type-constraint system finds an error it raises an exception. Exception handling is the process of responding to the occurrence, during computation, of exceptions (anomalous or exceptional situations).</p>
<p>Typically the errors reported when an exception is raised includes a dump of the program's state up until the point of the exception which is apropos as exceptions are unexpected.</p>
<p>A data validation framework can also be thought-of as a type system but one that is specifically designed to expect input errors and report user-friendly error messages.</p>
<p>Validation::Class may encounter exceptions as programmers defined validation rules which remain mutable. Validation::Class provides attributes for determining how the validation engine reacts to exceptions and validation failures:</p>

<pre>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        ignore_failure =&gt; 1, # do not throw errors if validation fails
        ignore_unknown =&gt; 0, # throw errors if unknown directives are found
        report_failure =&gt; 0, # register errors if &quot;method validations&quot; fail
        report_unknown =&gt; 0, # register errors if &quot;unknown directives&quot; are found
    );
</pre> <h3>Data Validation</h3>
<p>Once your fields are defined and you have your parameter rules configured as desired you will like use the validate method to perform all required operations. The validation operations occur in the following order:</p>

<pre>    normalization   (resetting fields, clearing existing errors, etc)
    pre-processing  (applying filters, etc)
    validation      (processing directives, etc)
    post-processing (applying filters, etc)
</pre>
<p>What gets validated is determined by the state and arguments passed to the validate method. The validate method determines what to validate in the following order:</p>

<pre>    checks the validation queue for fields
    checks arguments for regular expression objects and adds matching fields
    validates fields with matching parameters if no fields are specified
    validates all fields if no parameters are specified
</pre>
<p>It is also important to under what it means to declare a field as being required. A field is a data validation rule matching a specific parameter, A required field simply means that if-and-when a parameter is submitted, it is required to have a value. It does not mean that a field is always required to be validated.</p>
<p>Occasionally you may need to temporarily set a field as required or not-required for a specific validation operation. This requirement is referred to as the toggle function. The toggle function is enacted by prefixing a field name with a plus or minus sign (+|-) when passed to the validate method:</p>

<pre>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(fields =&gt; {...});
    # meaning, email is always required to have a value
    # however password and password2 can be submitted as empty strings
    # but if password and password2 have values they will be validated
    $rules-&gt;validate('+email', '-password', '-password2');
</pre>
<p>Here are a few examples and explanations of using the validate method:</p>

<pre>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(fields =&gt; {...});
    unless ($rules-&gt;validate) {
        # validate all fields with matching parameters
    }
    unless ($rules-&gt;validate) {
        # validate all fields because no parameters were submitted
    }
    unless ($rules-&gt;validate(qr/^email/)) {
        # validate all fields whose name being with email
        # e.g. email, email2, email_update
    }
    unless ($rules-&gt;validate('login', 'password')) {
        # validate the login and password specifically
        # regardless of what parameters have been set
    }
    unless ($rules-&gt;validate({ user =&gt; 'login', pass =&gt; 'password' })) {
        # map user and pass parameters to the appropriate fields as aliases
        # and validate login and password fields using the aliases
    }
</pre> <h2>BUILDING CLASSES</h2>
<p>This recipe displays the usage of keywords to configure a validation class.</p> <h3>Problem</h3>
<p>You want to know how to use the Validation::Class keywords to define a validation class.</p> <h3>Solution</h3>
<p>Use the keywords exported by Validation::Class to register validation rules, templates, profiles, methods and filters.</p> <h3>Discussion</h3>
<p>Your validation class can be thought of as your data-model/input-firewall. The benefits this approach provides might require you to change your perspective on parameter handling and workflow. Typically when designing an application we tend to name parameters arbitrarily and validate the same data at various stages during a program's execution in various places in the application stack. This approach is inefficient and prone to bugs and security problems.</p>
<p>To get the most out of Validation::Class you should consider each parameter hitting your application (individually) as a transmission fitting a very specific criteria, yes, like a field in a data model.</p>
<p>Your validation rules will act as filters which will reject or accept and format the transmission for use within your application, yes, almost exactly like a firewall.</p>
<p>A validation class is defined as follows:</p>

<pre>    package MyApp::Person;
    use Validation::Class;
    # a validation rule template
    mixin 'basic'  =&gt; {
        required   =&gt; 1,
        min_length =&gt; 1,
        max_length =&gt; 255,
        filters    =&gt; ['lowercase', 'alphanumeric']
    };
    # a validation rule
    field 'login'  =&gt; {
        mixin      =&gt; 'basic',
        label      =&gt; 'user login',
        error      =&gt; 'login invalid',
        validation =&gt; sub {
            my ($self, $field, $params) = @_;
            return $field-&gt;value eq 'admin' ? 1 : 0;
        }
    };
    # a validation rule
    field 'password'  =&gt; {
        mixin         =&gt; 'basic',
        label         =&gt; 'user password',
        error         =&gt; 'password invalid',
        validation    =&gt; sub {
            my ($self, $field, $params) = @_;
            return $field-&gt;value eq 'pass' ? 1 : 0;
        }
    };
    # a validation profile
    profile 'registration'  =&gt; sub {
        my ($self, @args) = @_;
        return $self-&gt;validate(qw(login password));
    };
    # an auto-validating method
    method 'registers'  =&gt; {
        input =&gt; 'registration',
        using =&gt; sub {
            my ($self, @args) = shift;
            # ... do something
        }
    };
    1;
</pre>
<p>The fields defined will be used to validate the specified input parameters. You specify the input parameters at/after instantiation, parameters should take the form of a hashref of key/value pairs passed to the params attribute, or attribute/value pairs. The following is an example on using your validate class to validate input in various scenarios:</p>

<pre>    # web app
    package MyApp;
    use MyApp::User;
    use Misc::WebAppFramework;
    get '/auth' =&gt; sub {
        # get user input parameters
        my $params = shift;
        # initialize validation class and set input parameters
        my $user = MyApp::User-&gt;new(params =&gt; $params);
        unless ($user-&gt;registers) {
            # print errors to browser unless validation is successful
            return $user-&gt;errors_to_string;
        }
        return 'you have authenticated';
    };
</pre>
<p>A field can have aliases, parameter names that if detected will be mapped to the parameter name matching the field definition. Multiple fields cannot have the same alias defined, such a configuration would result in a runtime error.</p>

<pre>    use MyApp::User;
    my $user = MyApp::User-&gt;new(params =&gt; $params);
    unless ($user-&gt;validate) {
        return $input-&gt;errors_to_string;
    }
    package MyApp::User;
    field 'email' =&gt; {
        ...,
        alias =&gt; [
            'emails',
            'email_address',
            'email_addresses'
        ]
    };
    package main;
    use MyApp::User;
    my  $user = MyApp::User-&gt;new(params =&gt; { email_address =&gt; '...' });
    unless ($user-&gt;validate('email'){
        return $user-&gt;errors_to_string;
    }
    # valid because email_address is an alias on the email field
</pre> <h2>INTEGRATING CLASSES AND FRAMEWORKS</h2>
<p>This recipe displays methods of configuring your validation class to cooperate with your pre-existing classes and object-system.</p> <h3>Problem</h3>
<p>You want to know how to configure Validation::Class to cooperate with pre-existing classes or object systems like Mo, Moo, Mouse, and Moose.</p> <h3>Solution</h3>
<p>Use a combination of techniques such as excluding keywords exported by Validation::Class and utilizing the initialize_validator method.</p> <h3>Discussion</h3>
<p>Validation::Class will atuomatically inject a method name `initialize_validator` if a pre-existing `new` method is dicovered which allows you to execute certain validation class normalization routines. When, the initialize_validator method is called is not important, it is only important that it is called before your object is used as a validation class object.</p>
<p>A validation class using Moose as an object system could be configured as follows:</p>

<pre>    package MyApp::Person;
    use Moose;
    use Validation::Class qw(fld mxn);
    # the order in which these frameworks are used is important
    # loading Moose first ensures that the Moose::Object constructor
    # has precedence
    sub BUILD {
        my ($self, $params) = @_;
        $self-&gt;initialize_validator($params);
    }
    mxn 'basic'  =&gt; {
        required   =&gt; 1,
        min_length =&gt; 1,
        max_length =&gt; 255,
        filters    =&gt; ['lowercase', 'alphanumeric']
    };
    fld 'login'  =&gt; {
        mixin =&gt; 'basic',
        label =&gt; 'user login',
        error =&gt; 'login invalid'
    };
    fld 'password'  =&gt; {
        mixin =&gt; 'basic',
        label =&gt; 'user password',
        error =&gt; 'password invalid'
    };
    has 'profile' =&gt; (
        is  =&gt; 'rw',
        isa =&gt; 'MyApp::Person::Profile'
    );
    1;
</pre> <h2>FILTERING DATA</h2>
<p>This recipe describes how to define filtering in your validation class rules.</p> <h3>Problem</h3>
<p>You want to know how to define filters to sanatize and transform your data although some transformations may need to occur after a successful validation.</p> <h3>Solution</h3>
<p>Data validation rules can be configured to apply filtering as both pre-and-post processing operations.</p> <h3>Discussion</h3>
<p>Validation::Class supports pre/post filtering but is configured to pre-filter incoming data by default. This means that based upon the filtering options supplied within the individual fields, filtering will happen before validation (technically at instantiation and again just before validation). As expected, this is configurable via the filtering attribute.</p>
<p>A WORD OF CAUTION: Validation::Class is configured to pre-filter incoming data which boosts application security and is best used with passive filtering (e.g. converting character case - filtering which only alters the input in predictable ways), versus aggressive filtering (e.g. formatting a telephone number) which completely and permanently changes the incoming data ... so much so that if the validation still fails ... errors that are reported may not match the data that was submitted.</p>
<p>If you're sure you'd rather employ aggressive filtering, I suggest setting the filtering attribute to 'post' for post-filtering or setting it to null and applying the filters manually by calling the <b>apply_filters()</b> method.</p> <h2>DELEGATING VALIDATION</h2>
<p>This recipe describes how to separate validation logic between multiple related classes.</p> <h3>Problem</h3>
<p>You want to know how to define multiple validation classes and pass input data and input parameters between them.</p> <h3>Solution</h3>
<p>Use classes as validation domains, as a space to logically group related validation rules, then use built-in methods to have multiple validation classes validate in-concert.</p> <h3>Discussion</h3>
<p>For larger applications where a single validation class might become cluttered and inefficient, Validation::Class comes equipped to help you separate your validation rules into separate classes.</p>
<p>The idea is that you'll end up with a main validation class (most likely empty) that will simply serve as your point of entry into your relative (child) classes. The following is an example of this:</p>

<pre>    package MyApp::User;
    use Validation::Class;
    field name      =&gt; { ... };
    field email     =&gt; { ... };
    field login     =&gt; { ... };
    field password  =&gt; { ... };
    package MyApp::Profile;
    use Validation::Class;
    field age       =&gt; { ... };
    field sex       =&gt; { ... };
    field birthday  =&gt; { ... };
    package MyApp;
    use Validation::Class;
    set classes =&gt; 1;
    package main;
    my $input = MyApp-&gt;new(params =&gt; $params);
    my $user = $input-&gt;class('user');
    my $profile = $input-&gt;class('profile');
    1;
</pre> <h2>INTROSPECT AND EXTEND</h2>
<p>This recipe describes how to peek under the curtain and leverage the framework for other purposes.</p> <h3>Problem</h3>
<p>You want to know how to use your data validation classes to perform other tasks programmatically (e.g. generate documentation, etc).</p> <h3>Solution</h3>
<p>By using the prototype class associated with your validation class you can introspect it's configuration and perform additional tasks programmatically.</p> <h3>Discussion</h3>
<p>Most users will never venture beyond the public API, but powerful abilities await the more adventureous developer and this section was written specifically for you. To assist you on along your journey, let me explain exactly what happens when you define and instantiate a validation class.</p>
<p>Classes are defined using keywords (field, mixin, filter, etc) which register rule definitions on a cached class profile (of-sorts) associated with the class which is being constructed. On instantiation, the cached class profile is cloned then merged with any arguments provided to the constructor, this means that even in a persistent environment the original class profile is never altered.</p>
<p>To begin introspection, simply look into the attributes attached to the class prototype, e.g. fields, mixins, filters, etc., the following examples will give you an idea of how to use introspection to extend your application code using Validation::Class.</p>
<p>Please keep in mind that Validation::Class is likely to already have most of the functionalty you would need to introspect your codebase. The following is an introspection design template that will work in most cases:</p>

<pre>    package MyApp::Introspect;
    use Validation::Class;
    load classes =&gt; 'MyApp'; # load MyApp and all child classes
    sub per_class {
        my ($self, $code) = @_;
        my %relatives = %{$self-&gt;proto-&gt;settings-&gt;{relatives}};
        while (my($parent, $children) =  each(%relatives)) {
            while (my($nickname, $namespace) = each(%{$children})) {
                # do something with each class
                $code-&gt;($namespace);
            }
        }
    }
    sub per_field_per_class {
        my ($self, $code) = @_;
        $self-&gt;per_class(sub{
            my $namespace = shift;
            my $class = $namespace-&gt;new;
            foreach my $field ($class-&gt;fields-&gt;values) {
                # do something with each field in each class
                $code-&gt;($class, $class-&gt;fields-&gt;{$field});
            }
        });
    }
</pre> <h2>CLIENT-SIDE VALIDATION</h2>
<p>This recipe describes how to generate JSON objects which can be used to validate user input in the web-browser (client-side).</p> <h3>Problem</h3>
<p>You want to know how to make the most out of your data validation rules by making your configuration available as JSON objects in the browser.</p> <h3>Solution</h3>
<p>Using introspection, you can leverage the prototype class associated with your validation class to generate JSON objects based on your validation class configuration.</p> <h3>Discussion</h3>
<p>In the context of a web-application, it is often best to perform the initial input validation on the client (web-browser) before submitting data to the server for further validation and processing. In the following code we will generate javascript objects that match our Validation::Class data models which we will then use with some js library to validate form data, etc.</p>
<p>... example validation class</p>

<pre>    package MyApp::Model;
    use Validation::Class;
    use Validation::Class::Plugin::JavascriptObjects;
    mxn scrub =&gt; {
        filters =&gt; ['trim', 'strip']
    };
    fld login =&gt; {
        mixin    =&gt; 'scrub'
        email    =&gt; 1,
        required =&gt; 1,
        alias    =&gt; 'user',
    };
    fld password    =&gt; {
        mixin       =&gt; 'scrub',
        required    =&gt; 1,
        alias       =&gt; 'pass',
        min_length  =&gt; 5,
        min_symbols =&gt; 1,
        min_alpha   =&gt; 1,
        min_digits  =&gt; 1
    };
</pre>
<p>... in your webapp controller</p>

<pre>    get '/js/model'   =&gt; sub {
        my $model     = MyApp::Model-&gt;new;
        # generate the JS object
        my $data = $model-&gt;plugin('javascript_objects')-&gt;render(
            namespace =&gt; 'validate.model',
            fields    =&gt; [qw/email password/],
            include   =&gt; [qw/required email minlength maxlength/]
        )
        return print $data;
    };
</pre>
<p>The output of the /js/model route should generate a javascript object which looks similar to the following:</p>

<pre>    var validate = {
        &quot;model&quot; : {
            &quot;email&quot; : {
               &quot;minlength&quot; : 3,
               &quot;required&quot; : 1,
               &quot;maxlength&quot; : 255
            },
            &quot;password&quot; : {
               &quot;minlength&quot; : 5,
               &quot;required&quot; : 1,
               &quot;maxlength&quot; : 255
            }
        }
    };
</pre>
<p>If its not obvious yet, we can now easily use this generated javascript API with jQuery (or other client-side library) to validate form data, etc.</p>

<pre>    &lt;!DOCTYPE html&gt;
    &lt;html&gt;
        &lt;head&gt;
            &lt;title&gt;AUTH REQUIRED&lt;/title&gt;
            &lt;script type=&quot;text/javascript&quot; src=&quot;/js/jquery.js&quot;&gt;&lt;/script&gt;
            &lt;script type=&quot;text/javascript&quot; src=&quot;/js/jquery.validate.js&quot;&gt;&lt;/script&gt;
            &lt;script type=&quot;text/javascript&quot; src=&quot;/js/model&quot;&gt;&lt;/script&gt;
            &lt;script type=&quot;text/javascript&quot;&gt;
                $(document).ready(function() {
                    $(&quot;#form&quot;).validate({rules:validate.model});
                });
            &lt;/script&gt;
        &lt;/head&gt;
        &lt;body&gt;
            &lt;div&gt;[% input.errors_to_string %]&lt;/div&gt;
            &lt;form id=&quot;form&quot; autocomplete=&quot;off&quot; method=&quot;post&quot; action=&quot;/&quot;&gt;
            &lt;fieldset&gt;
                &lt;legend&gt;&lt;h2&gt;&lt;strong&gt;Halt&lt;/strong&gt;, who goes there?&lt;/h2&gt;&lt;/legend&gt;
                &lt;label for=&quot;email&quot;&gt;Email&lt;/label&gt;&lt;br/&gt;
                &lt;input id=&quot;email&quot; name=&quot;email&quot; value=&quot;&quot; /&gt;&lt;br/&gt;
                &lt;label for=&quot;password&quot;&gt;Password&lt;/label&gt;&lt;br/&gt;
                &lt;input id=&quot;password&quot; name=&quot;password&quot; type=&quot;password&quot; /&gt;&lt;br/&gt;
                &lt;br/&gt;&lt;input type=&quot;submit&quot; value=&quot;Submit&quot; /&gt;
            &lt;/fieldset&gt;
            &lt;/form&gt;
        &lt;/body&gt;
    &lt;/html&gt;
</pre> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
