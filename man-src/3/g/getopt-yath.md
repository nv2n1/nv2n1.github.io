---
title: "Getopt::Yath(3)"
name: "getopt-yath"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath/"
description: "Getopt::Yath – Option processing yath style."
---

<p>Getopt::Yath – Option processing yath style.</p> <h2>DESCRIPTION</h2>
<p>This is the getopt processor yath uses. It should work perfectly fine outside of yath as well.</p> <h2>SYNOPSIS</h2>
<h3>DEFINING OPTIONS</h3><pre><code>    package My::Package;
    use Getopt::Yath;
    # Include options from other modules that use Getopt::Yath
    include_options(
        'Some::Options::Package',
        ...,
    );
    # an option group is basically a way to specify common parameters for all
    # options defined in the codeblock.
    option_group {category =&gt; 'Human readable category', group =&gt; 'settings_group'} =&gt; sub {
        # In addition to the fields specified here, all the fields from the
        # 'option_group' above are included:
        option verbose =&gt; (
            type =&gt; 'Bool',                 # This is a boolean type, it does not take an argument
            # Optional fields
            short =&gt; 'v',                   # Allow -v in addition to --verbose
            default =&gt; 0,                   # What value to use if none is specified (booleans default to 0 anyway)
            from_env_vars =&gt; ['VERBOSE'],   # If the $VERBOSE environment variable is set, this will be set to true.
            set_env_vars  =&gt; ['VERBOSE'],   # If this is set to true it will also set the $VERBOSE environment variable
            description =&gt; "This turns on verbose output",
        );
        option username =&gt; (
            type =&gt; 'Scalar',           # Scalar type, requires an argument
            # Optional
            short =&gt; 'U',               # Allow: -U Bob
            alt =&gt; ['user', 'uname'],   # Allow: --user Bob, --uname Bob
            from_env_vars =&gt; ['USER'],  # Get the value from the $USER env var if it is not provided.
            default =&gt; sub { "bob" . rand(100) }, # If none is specified, and the env var is empty, generate a default.
            description =&gt; "This sets your username",
        );
        # Other options
        ...
    };</code></pre><h3>PARSING OPTIONS</h3><pre><code>    my $parsed = parse_options(
        ['-v', '--user', 'fred', 'not_an_opt', '--', '--will-not-process'],    # Normally you might pass in \@ARGV
        skip_non_opts =&gt; 1,                                                    # Skip non-opts, that is any argument that does not start with a '-' it will just skip.
        stops         =&gt; ['--'],                                               # Stop processing
        no_set_env    =&gt; 1,                                                    # Do not actually change %ENV
        groups        =&gt; { ':{' =&gt; '}:' },                                     # Arguments between the :{ and }: will be captured into an arrayref, they can be used as option values, or stand-alone
    );</code></pre><p>$parsed is a Getopt::Yath::State object:</p><pre><code>    $parsed-&gt;cleared;     # {} - Options that were cleared with --no-opt
    $parsed-&gt;skipped;     # ['not_an_opt'] - Skipped non options
    $parsed-&gt;settings;    # Blessed as Getopt::Yath::Settings
                          #   -&gt;settings_group (Blessed as Getopt::Yath::Settings::Group)
                          #       -&gt;verbose  == 1
                          #       -&gt;username == 'fred'
    $parsed-&gt;stop;        # '--' - We stopped at '--', if there was no '--' this would be undef
    $parsed-&gt;remains;     # ['--will-not-process'] - Stuff after the '--' that we did not process
    $parsed-&gt;modules;     # {'My::Package' =&gt; 2} - Any module that provided options that were seen
    $parsed-&gt;env;         # {'VERBOSE' =&gt; 1} - Environment variables that would have been set</code></pre><h3>GENERATING COMMAND LINE HELP OUTPUT:</h3><pre><code>    sub help {
        print options()-&gt;docs('cli');
    }
    help();</code></pre><p>Produces:</p><pre><code>    Human readable category
     --username ARG,  --username=ARG,  --user ARG,  --user=ARG,  --uname ARG
     --uname=ARG,  -U ARG,  -U=ARG,  --no-username
       This sets your username
       Can also be set with the following environment variables: USER
     --verbose,  -v,  --no-verbose
       This turns on verbose output
       Can also be set with the following environment variables: VERBOSE
       The following environment variables will be set after arguments are processed: VERBOSE</code></pre><h3>GENERATING POD:</h3><pre><code>    sub pod {
        print options()-&gt;docs('pod', head =&gt; 2); # The '2' specifies what heading level to use
    }
    pod();</code></pre><p>Produces:</p><pre><code>   =head2 Human readable category
   =over 4
   =item --username ARG
   =item --username=ARG
   =item --user ARG
   =item --user=ARG
   =item --uname ARG
   =item --uname=ARG
   =item -U ARG
   =item -U=ARG
   =item --no-username
   This sets your username
   Can also be set with the following environment variables: C&lt;USER&gt;
   =item --verbose
   =item -v
   =item --no-verbose
   This turns on verbose output
   Can also be set with the following environment variables: C&lt;VERBOSE&gt;
   The following environment variables will be set after arguments are processed: C&lt;VERBOSE&gt;
   =back</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>$opts = <b>options()</b></dt> 
<dd>This will return an Getopt::Yath::Instance object. This object holds all the defined options, and does all the real work under the hood.</dd> 
<dt>$parsed = parse_options(\@ARGV)</dt> 
 
<dt>$parsed = parse_options(\@ARGV, %PARAMS)</dt> 
<dd>This processes an arrayref of command line arguments and returns a Getopt::Yath::State object. If there is a problem parsing, such as invalid options in the array, exceptions will be thrown. <p>See Getopt::Yath::State for the full list of accessors on the returned object.</p> <p>Available parameters that affect parsing are:</p> </dd>
</dl> <dl> 
<dt>stops =&gt; \@STOP_LIST</dt> 
 
<dt>stops =&gt; ['--']</dt> 
<dd>This is a list of string that if encountered should stop the parsing process. The string encountered will be available via &quot;$parsed-&gt;stop&quot;. Any unparsed arguments after the stop will be available via &quot;$parsed-&gt;remains&quot;. <p>This is mostly useful for supporting the &quot;--&quot; option.</p> </dd> 
<dt>groups =&gt; \%GROUP_BORDERS</dt> 
 
<dt>groups =&gt; { ':{' =&gt; '}:' }</dt> 
<dd>Arguments between the specified start and end tokens will be grouped together into an arrayref.</dd> 
<dt>stop_at_non_opts =&gt; BOOL</dt> 
<dd>This will cause parsing to stop at any non-option. A non-option in this case is any argument that does not start with a &quot;-&quot;. <p>The item stopped at will be available via &quot;$parsed-&gt;stop&quot; with the remaining arguments available via &quot;$parsed-&gt;remains&quot;.</p> </dd> 
<dt>skip_non_opts =&gt; BOOL</dt> 
<dd>This will skip any non-option encountered. A non-option is any argument that does not start with &quot;-&quot;. All skipped items will be available via &quot;$parsed-&gt;skipped&quot;.</dd> 
<dt>skip_invalid_opts =&gt; BOOL</dt> 
<dd>This will skip any invalid option encountered. This includes any argument that starts with &quot;-&quot; but is not a valid option. All skipped items will be available via &quot;$parsed-&gt;skipped&quot;.</dd> 
<dt>stop_at_invalid_opts =&gt; BOOL</dt> 
<dd>This will cause parsing to stop at any invalid option. This includes any argument that starts with &quot;-&quot; but is not a valid option. <p>The item stopped at will be available via &quot;$parsed-&gt;stop&quot; with the remaining arguments available via &quot;$parsed-&gt;remains&quot;.</p> </dd> 
<dt>no_set_env =&gt; BOOL</dt> 
<dd>Set this to true to prevent any modifications to %ENV. <p>&quot;$parsed-&gt;env&quot; will contain the environment variable changes that would have been made.</p> <p><b>Note:</b> The env accessor is always populated even if %ENV is modified directly.</p> </dd>
</dl> 
<dl> 
<dt>include_options('Options::Module::A', 'Options::Module::B', ...)</dt> 
<dd>This allows you to build libraries of &quot;Getopt::Yath&quot; options and include them as needed. Options from the specified libraries will be merged into the current packages options.</dd> 
<dt>option_group \%fields =&gt; sub { ... }</dt> 
 
<dt>option_group {group =&gt; 'my_group'} =&gt; sub { option ...; ... }</dt> 
<dd>Create a group of options with common parameters.</dd> 
<dt>option TITLE =&gt; \%SPECIFICATION</dt> 
 
<dt>option TITLE =&gt; (type =&gt; '+My::Type', ...)</dt> 
 
<dt>option TITLE =&gt; (type =&gt; 'Getopt::Yath::Option::Type', ...)</dt> 
 
<dt>option TITLE =&gt; (type =&gt; 'Type', ...)</dt> 
<dd>This is used to define a single option. You must specify an option NAME and 'type', which must be a valid Getopt::Yath::Option subclass. <p>The TITLE is used to produce default values for the 'field' and 'name' fields, both of which can be specified directly if the automatic values are not sufficient. 'field' gets the value of title with dashes replaced by underscores. 'name' gets the value of title with underscores replaced with dashes.</p> <p>Most of the time you can just list the type as the part after the last &quot;::&quot; in &quot;Getopt::Yath::Option::TYPE&quot;. You can also specify &quot;Getopt::Yath::Option::TYPE&quot; or &quot;Getopt::Yath::Option::TYPE::SubType&quot; directly. However if you need to use a module that is not in the &quot;Getopt::Yath::Option::&quot; namespace you will need to prefix the module with a &quot;+&quot; to indicate that.</p> </dd> 
<dt>option_post_process sub { ... }</dt> 
 
<dt>option_post_process $weight, sub { ... }</dt> 
 
<dt>option_post_process $weight, $applicable, sub { ... }</dt> 
<dd>Register a callback to run after all options have been parsed. The callback receives the Getopt::Yath::Instance object and the parse state hashref as arguments. <p>$weight controls execution order (lower weights run first, default is 0). $applicable is an optional coderef that determines whether this post-processor should run; if provided it receives the post-process entry, the instance, and the settings object. If used inside an &quot;option_group&quot; block, the group's &quot;applicable&quot; is inherited when none is specified.</p>  <pre>    option_post_process 100 =&gt; sub {
        my ($instance, $state) = @_;
        # Do something after all options are parsed
    };
    </pre> </dd> 
<dt>category_sort_map(%map)</dt> 
<dd>Set the sort order for option categories in documentation output. Categories with lower values are listed first. By default, &quot;NO CATEGORY - FIX ME&quot; is sorted to 99999 (last).  <pre>    category_sort_map(
        'Display Options' =&gt; 1,
        'Runner Options'  =&gt; 2,
        'Logging Options' =&gt; 3,
    );
    </pre> </dd>
</dl> <h2>OPTION TYPES AND SPECIFICATIONS</h2> <h3>REQUIRED WITH NO DEFAULTS</h3>
<dl> 
<dt>title</dt> 
<dd>This is the first argument to option(). It is used to build the default values for both &quot;field&quot; and &quot;name&quot;.</dd> 
<dt>group =&gt; &quot;group_name&quot;</dt> 
<dd>Name of the field to use in the options hash under which the option will be listed: <p>&quot;$parsed-&gt;{options}-&gt;{$group}-&gt;{$field_name} = $val&quot;</p> </dd> 
<dt>type =&gt; 'TypeName'</dt> 
 
<dt>type =&gt; 'Getopt::Yath::Option::TypeName'</dt> 
 
<dt>type =&gt; '+My::Custom::Type'</dt> 
<dd>This must be a valid Getopt::Yath::Option subclass:</dd>
</dl> <dl> 
<dt>Scalar</dt> 
<dd>Takes a scalar value. A value is required. Can be used as &quot;--opt VAL&quot; or &quot;--opt=val&quot;. &quot;--no-opt&quot; can be used to clear the value.</dd> 
<dt>Bool</dt> 
<dd>Is either on or off. &quot;--opt&quot; will turn it on. &quot;--no-opt&quot; will turn it off. Default is off unless the &quot;default&quot; is parameter is provided.</dd> 
<dt>Count</dt> 
<dd>Is an integer value, default is to start at 0. &quot;--opt&quot; increments the counter. &quot;--no-opt&quot; resets the counter. &quot;--opt=VAL&quot; can be used to specify a desired count.</dd> 
<dt>List</dt> 
<dd>Can take multiple values. &quot;--opt VAL&quot; appends a value to the list. &quot;--no-opt&quot; will empty the list. If a &quot;split_on&quot; parameter is provided then a single use can set multiple values. For example if &quot;split_on&quot; is set to &quot;,&quot; then &quot;--opt foo,bar&quot; is provided, then &quot;foo&quot; and &quot;bar&quot; will both be added to the list.</dd> 
<dt>Map</dt> 
<dd>Expects all values to be &quot;key=value&quot; pairs and produces a hashref. &quot;--opt foo=bar&quot; will set &quot;$h{foo} = 'bar'&quot;. If a &quot;split_on&quot; parameter is provided then a single use can set multiple values. For example if &quot;split_on&quot; is set to &quot;,&quot; then &quot;--opt foo=bar,baz=bat&quot; is provided, then the result will have &quot;$h{foo} = 'bar'; $h{baz} = 'bat'&quot;.</dd> 
<dt>Auto</dt> 
<dd>This type has an 'autofill' value that is used if no argument is provided to the parameter, IE &quot;--opt&quot;. But can also be given a specific value using &quot;--opt=val&quot;. It <b>DOES NOT</b> support &quot;--opt VAL&quot; which will most likely result in an exception.</dd> 
<dt>AutoList</dt> 
<dd>This is a combination of 'Auto' and 'List' types. The no-arg form &quot;--opt&quot; will add the default values(s) to the list. The &quot;--opt=VAL&quot; form will add additional values.</dd> 
<dt>AutoMap</dt> 
<dd>This is a combination of 'Auto' and 'Map' types. The no-arg form &quot;--opt&quot; will add the default key+value pairs to the hash. The &quot;--opt=KEY=VAL&quot; form will add additional values.</dd> 
<dt>PathList</dt> 
<dd>Like List, but values are treated as file paths and may contain shell-style wildcards (globs) which are expanded. For example, &quot;--opt 'lib/*.pm'&quot; will expand to all matching files.</dd> 
<dt>AutoPathList</dt> 
<dd>Like PathList with autofill support. The no-arg form &quot;--opt&quot; adds the autofill paths, while &quot;--opt=path&quot; adds a specific path.</dd> 
<dt>BoolMap</dt> 
<dd>Match several &quot;--OPTION-XXX&quot; and &quot;--no-OPTION-XXX&quot; options based on a regex pattern, populating a hashref where each matched key is given a true or false value depending on the &quot;--no-&quot; prefix. Requires a &quot;pattern&quot; attribute.</dd>
</dl>  <h3>REQUIRED WITH SANE DEFAULTS</h3>
<dl> 
<dt>field =&gt; &quot;field_name&quot;</dt> 
<dd>Name of the field to use in the group hash for the result of parsing arguments. <p>&quot;$parsed-&gt;{options}-&gt;{$group}-&gt;{$field_name} = $val&quot;</p> <p>Default is to take the &quot;title&quot; value and replace any dashes with underscores.</p> </dd> 
<dt>name =&gt; &quot;option-name&quot;</dt> 
<dd>Primary name for the option &quot;--option-name&quot;. <p>Default is to take the &quot;title&quot; value and replace any underscores with dashes.</p> </dd> 
<dt>trace =&gt; [$caller, $file, $line]</dt> 
<dd>This normally resolves to the place option() was called. You can manually override it with a custom value, but you should rarely ever need to.</dd> 
<dt>category =&gt; &quot;Human Readable documentation category&quot;</dt> 
<dd>When producing POD or command line documentation, options are put into &quot;categories&quot; which should be the human readable version of the &quot;group&quot; field. <p>Default is &quot;NO CATEGORY - FIX ME&quot;.</p> </dd> 
<dt>description =&gt; &quot;Explanation of what the option controls&quot;</dt> 
<dd>Document what the option controls or does. <p>Default is 'NO DESCRIPTION - FIX ME'.</p> </dd>
</dl> <h3>OPTIONAL</h3>
<dl> 
<dt>short =&gt; 's'</dt> 
<dd>Specify a short flag to use. This is how you provide single-dash single-letter options.</dd>
</dl> <dl> 
<dt>&quot;-s&quot;</dt> 
<dd>If no argument is required this form is available.</dd> 
<dt>&quot;-s=VAL&quot;</dt> 
<dd>If an argument is allowed this form is available</dd> 
<dt>&quot;-sVAL&quot;</dt> 
<dd>If an argument is allowed, and this form is not directly disabled by the type (Types can override allows_shortval() to return false to forbid this form. Currently Getopt::Yath::Option::Bool and Getopt::Yath::Option::Count disable this form.</dd> 
<dt>&quot;-sss&quot;</dt> 
<dd>So far only the Getopt::Yath::Option::Count type makes use of this. It allows you to add the flag multiple times after a single dash to increment the count.</dd>
</dl> 
<dl> 
<dt>alt =&gt; \@LIST</dt> 
 
<dt>alt =&gt; ['alt1', 'alt2']</dt> 
<dd>Specify alternate or alias names that can be used to set or toggle a field. <p>&quot;--alt1&quot; &quot;--alt2 foo&quot;</p> </dd> 
<dt>prefix =&gt; &quot;a-prefix&quot;</dt> 
<dd>Specify a prefix to attach to the name, and to any alternate names. This is mainly useful when specifying an option group:  <pre>    option_group {prefix =&gt; 'foo'} =&gt; sub {
        option bar =&gt; (
            type =&gt; &quot;Bool&quot;,
        );
    };
    </pre> <p>This would then be used as &quot;--foo-bar&quot;</p> </dd> 
<dt>module =&gt; 'My::Module'</dt> 
<dd>Specify the module the argument should be associated with. This defaults to the caller, so usually you do not need to specify it. <p>This is mainly used in the case of plugins we only want to load if the option is used.</p> </dd> 
<dt>no_module =&gt; BOOL</dt> 
<dd>Default is 0. When this is set to true the module name is not used.</dd> 
<dt>applicable =&gt; sub { my $options = shift; ... ? 1 : 0 }</dt> 
<dd>This can be used to dynamically show/hide options. When this returns false the option will not be available.</dd> 
<dt>initialize =&gt; $scalar</dt> 
 
<dt>initialize =&gt; sub { ... }</dt> 
<dd>Initialize the value to this before any arguments are parsed. This is mainly used so that Getopt::Yath::Option::Map can start with an empty hash, and Getopt::Yath::Option::List can be initialized to an empty arrayref. <p>This can be a simple scalar (string or number, not a reference), or it may be a codeblock that returns anything you want. Only 1 item should be returned, extra values will result in undefined behavior. For a map this should return an empty hashref, for a list it should return an empty arrayref.</p> </dd> 
<dt>clear =&gt; $scalar</dt> 
 
<dt>clear =&gt; sub { ... }</dt> 
<dd>Similar to &quot;initialize&quot;, but this is used when clearing the value. For things like 'Map' this should return a hashref, etc.</dd> 
<dt>default =&gt; $scalar</dt> 
 
<dt>default =&gt; sub { ... }</dt> 
<dd>Set a default to use if no value is provided at the command line. <p>This can be a simple scalar (string or number, not a reference), or it may be a codeblock that returns anything you want.</p> <p>Most options will only accept a single default value. Getopt::Yath::Option::Map and Getopt::Yath::Option::List support a list of defaults for setting key/value pairs, or adding items to an array.</p> <p>These are valid for anything:</p>  <pre>    default =&gt; 'foo',
    default =&gt; 123,
    default =&gt; sub { &quot;hi&quot; }
    </pre> <p>This is valid for an Getopt::Yath::Option::Map:</p>  <pre>    default =&gt; sub { return ('foo' =&gt; 'bar') }
    </pre> <p>This is valid for a Getopt::Yath::Option::List:</p>  <pre>    default =&gt; sub { return (1, 2, 3, 4) }
    </pre> </dd> 
<dt>autofill =&gt; $scalar</dt> 
 
<dt>autofill =&gt; sub { ... }</dt> 
<dd>This is used for Getopt::Yath::Option::Auto and similar. This is the value used if the command line option is provided, but no value is provided with it. <p>This can be a simple scalar (string or number, not a reference), or it may be a codeblock that returns anything you want.</p> <p>Most options will only accept a single autofill value. Getopt::Yath::Option::Map and Getopt::Yath::Option::List support a list of autofill data for setting key/value pairs, or adding items to an array.</p> <p>These are valid for anything:</p>  <pre>    autofill =&gt; 'foo',
    autofill =&gt; 123,
    autofill =&gt; sub { &quot;hi&quot; }
    </pre> <p>This is valid for an Getopt::Yath::Option::Map:</p>  <pre>    autofill =&gt; sub { return ('foo' =&gt; 'bar') }
    </pre> <p>This is valid for a Getopt::Yath::Option::List:</p>  <pre>    autofill =&gt; sub { return (1, 2, 3, 4) }
    </pre> </dd> 
<dt>normalize =&gt; sub { my ($input) = @_; ...; return $output }</dt> 
<dd>If you wish to normalize or transform a value then you use this hook. The sub will get the option and the input value as its arguments. You should return the new value to set, or the input value if it does not need to change.</dd> 
<dt>trigger =&gt; sub { my ($opt, %params) = @_; ... }</dt> 
<dd>This will be called any time the option is parsed from the command line, or whenever the command line clears the option. <p><b>NOTE:</b> It will not run when initial, autofill, or default values are set.</p> <p>The %params passed into the sub look like this:</p>  <pre>    (
        # If this trigger is called because the value is cleared via --no-OPT:
        action =&gt; 'clear',
        val    =&gt; undef,
        # If a value is set because of --opt being parsed:
        action   =&gt; 'set',
        val      =&gt; [...],
        ref      =&gt; $ref,
        state    =&gt; $state,
        options  =&gt; $self,
        settings =&gt; $settings,
        group    =&gt; $group,
    );
    </pre> <p>Note that val is always passed in as an arrayref. For simple scalar type options this will only ever have 1 value. For list or map types it may have multiple values, also note that for such types the trigger will only see the newly added values in the 'val' arrayref, not the values already included, which is important as list and map types can be built over several assignments.</p> </dd> 
<dt>from_env_vars =&gt; \@LIST</dt> 
<dd>A list of environment variables that will be used to populate the option's initial value. These will be checked in order, the first one that is set is the one that will be used, others will not be checked once a value is found. This will prevent the default value from being used, but using the option on the command line will override it. <p><b>Note:</b> that an environment variable can be prefixed with a &quot;!&quot; to indicate the value should be boolean-inverted. This means that an option like &quot;quiet&quot; can have &quot;from_env_vars =&gt; ['!VERBOSE']&quot; to be set to true when the VERBOSE env var is false. This also works when setting a variable, so you could have &quot;set_env_vars =&gt; ['!VERBOSE']&quot;.</p> </dd> 
<dt>clear_env_vars =&gt; \@LIST</dt> 
<dd>A list of environment variables to clear after the options are all populated. This is useful if you want to use an env var to set an option, but want to make sure no child processes see the environment variable.</dd> 
<dt>set_env_vars =&gt; \@LIST</dt> 
<dd>A list of environment variables that will be set to the value of this option (if it is set) when argument processing is complete. <p><b>Note:</b> This is only supported in types that have a single value, maps and lists are not supported.</p> <p><b>Note:</b> that an environment variable can be prefixed with a &quot;!&quot; to indicate the value should be boolean-inverted. This means that an option like &quot;quiet&quot; can have &quot;from_env_vars =&gt; ['!VERBOSE']&quot; to be set to true when the VERBOSE env var is false. This also works when setting a variable, so you could have &quot;set_env_vars =&gt; ['!VERBOSE']&quot;.</p> </dd> 
<dt>short_examples =&gt; \@LIST</dt> 
 
<dt>short_examples =&gt; ['', 'ARG', '=ARG']</dt> 
 
<dt>short_examples =&gt; [' ARG', '=ARG']</dt> 
<dd>Override the default list of arguments when generating docs. This is used for the short form (single dash followed by a single letter and then a value &quot;-Ilib&quot;, &quot;-I lib&quot;, &quot;-I=lib&quot;, &quot;-v&quot;, &quot;-vv&quot;, &quot;-vvv...&quot;) documentation.</dd> 
<dt>long_examples =&gt; \@LIST</dt> 
 
<dt>long_examples =&gt; ['', '=ARG']</dt> 
 
<dt>long_examples =&gt; [' ARG', '=ARG']</dt> 
<dd>Override the default list of arguments when generating docs. This is used for the long form (double-dash and option name and then a value &quot;--include&quot;, &quot;--include=lib&quot;, &quot;--include lib&quot;) documentation.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Getopt-Yath can be found at &lt;http://github.com/Test-More/Getopt-Yath/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>
