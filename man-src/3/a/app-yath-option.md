---
title: "App::Yath::Option(3)"
name: "app-yath-option"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-option/"
description: "App::Yath::Option – Representation of a yath option."
---

<p>App::Yath::Option – Representation of a yath option.</p> <h2>DESCRIPTION</h2>
<p>This class represents a single command line option for yath.</p> <h2>SYNOPSIS</h2>
<p>You usually will not be creating option instances directly. Usually you will use App::Yath::Options which provides sugar, and helps make sure options get to the right place.</p><pre><code>    use App::Yath::Options;
    # You can specify a single option:
    option color =&gt; (
        prefix      =&gt; 'display',
        category    =&gt; "Display Options",
        description =&gt; "Turn color on, default is true if STDOUT is a TTY.",
        default     =&gt; sub { -t STDOUT ? 1 : 0 },
    );
    # If you are specifying multiple options you can use an option_group to
    # define common parameters.
    option_group {prefix =&gt; 'display', category =&gt; "Display Options"} =&gt; sub {
        option color =&gt; (
            description =&gt; "Turn color on, default is true if STDOUT is a TTY.",
            default     =&gt; sub { -t STDOUT ? 1 : 0 },
        );
        option verbose =&gt; (
            short       =&gt; 'v',
            type        =&gt; 'c',
            description =&gt; "Be more verbose",
            default     =&gt; 0,
        );
    };</code></pre><h2>ATTRIBUTES</h2>
<p>These can be provided at object construction, or are generated internally.</p> <h3>CONSTRUCTION ONLY</h3>
<dl> 
<dt>applicable =&gt; sub { ... }</dt> 
<dd>This is callback is used by the applicable() method.  <pre>    option foo =&gt; (
        ...,
        applicable =&gt; sub {
            my ($opt, $options) = @_;
            ...
            return $bool;
        },
    );
    </pre> </dd>
</dl> <h3>READ-ONLY</h3>
<p><i>REQUIRED</i></p>
<dl> 
<dt>$class-&gt;new(prefix =&gt; 'my_prefix')</dt> 
 
<dt>$scalar = $opt-&gt;<b>prefix()</b></dt> 
<dd>A prefix is required. All options have their values inserted into the settings structure, an instance of Test2::Harness::Settings. The structure is &quot;$settings-&gt;PREFIX-&gt;OPTION&quot;. <p>If you do not specify a &quot;name&quot; attribute then the default name will be &quot;PREFIX-TITLE&quot;. The name is the main command line argument, so &quot;--PREFIX-TITLE&quot; is the default name.</p> </dd> 
<dt>$class-&gt;new(type =&gt; $type)</dt> 
 
<dt>$type = $opt-&gt;<b>type()</b></dt> 
<dd>All options must have a type, if non is specified the default is 'b' aka boolean. <p>Here are all the possible types, along with their aliases. You may use the type character, or any of the aliases to specify that type.</p> </dd>
</dl> <dl> 
<dt>b bool boolean</dt> 
<dd>True of false values, will be normalized to 0 or 1 in most cases.</dd> 
<dt>c count counter counting</dt> 
<dd>Counter, starts at 0 and then increments every time the option is used.</dd> 
<dt>s scalar string number</dt> 
<dd>Requires an argument which is treated as a scalar value. No type checking is done by the option itself, though you can check it using &quot;action&quot; or &quot;normalize&quot; callbacks which are documented under those attributes.</dd> 
<dt>m multi multiple list array</dt> 
<dd>Requires an argument which is treated as a scalar value. Can be used multiple times. All arguments provided are appended to an array.</dd> 
<dt>d def default</dt> 
<dd>Argument is optional, scalar when provided. &quot;--opt=arg&quot; to provide an argument, &quot;--opt arg&quot; will not work, &quot;arg&quot; will be seen as its own item on the command line. Can be specified without an arg &quot;--opt&quot; to signify a default argument should be used (set via the &quot;action&quot; callback, not the &quot;default&quot; attribute which is a default value regardless of if the option is used.) <p>Real world example from the debug options (simplified for doc purposes):</p>  <pre>    option summary =&gt; (
        type        =&gt; 'd',
        description =&gt; &quot;Write out a summary json file, if no path is provided 'summary.json' will be used. The .json extension is added automatically if omitted.&quot;,
        long_examples =&gt; ['', '=/path/to/summary.json'],
        # New way to specify an auto-fill value for when no =VAL is provided.
        # If you do not specify this the default autofill is '1' for legacy support.
        autofill =&gt; 'VALUE',
        # Old way to autofill a value (default is 1 for auto-fill)
        # Using autofill is significantly better.
        # You can also use action for additional behavior along with autofill,
        # but the default will be your auto-fill value, not '1'.
        action =&gt; sub {
            my ($prefix, $field, $raw, $norm, $slot, $settings) = @_;
            # $norm will be '1' if option was used without an argument, so we
            # just use the provided value when it is not 1'.
            return $$slot = $norm unless $norm eq '1';
            # $norm was 1, so this is our no-arg &quot;default&quot; behavior
            # Do nothing if a value is already set
            return if $$slot;
            # Set the default value of 'summary.json'
            return $$slot = 'summary.json';
        },
    );
};
    </pre> </dd> 
<dt>D multi-def multiple-default list-default array-default</dt> 
<dd>This is a combination of &quot;d&quot; and &quot;m&quot;. You can use the opt multiple times to list multiple values, and you can call it without args to add a set of &quot;default&quot; values (not to be confused with THE default attribute, which is used even if the option never appears on the command line.) <p>Real world example (simplified for doc purposes):</p>  <pre>    option dev_libs =&gt; (
        type  =&gt; 'D',
        short =&gt; 'D',
        name  =&gt; 'dev-lib',
        category    =&gt; 'Developer',
        description =&gt; 'Add paths to @INC before loading ANYTHING. This is what you use if you are developing yath or yath plugins to make sure the yath script finds the local code instead of the installed versions of the same code. You can provide an argument (-Dfoo) to provide a custom path, or you can just use -D without and arg to add lib, blib/lib and blib/arch.',
        long_examples  =&gt; ['', '=lib'],
        short_examples =&gt; ['', '=lib', 'lib'],
        # New way to specify the auto-fill values. This may be a single scalar,
        # or an arrayref.
        autofill =&gt; [ 'lib', 'blib/lib', 'blib/arch' ],
        # Old way to specify the auto-fill values.
        action =&gt; sub {
            my ($prefix, $field, $raw, $norm, $slot, $settings) = @_;
            # If no argument was provided use the 'lib', 'blib/lib', and 'blib/arch' defaults.
            # If an argument was provided, use it.
            push @{$$slot} =&gt; ($norm eq '1') ? ('lib', 'blib/lib', 'blib/arch') : ($norm);
        },
    );
    </pre> </dd> 
<dt>h hash</dt> 
<dd>The hash type. Each time the option is used it is to add a single key/value pair to the hash. Use an &quot;=&quot; sign to split the key and value. The option can be used multiple times. A value is required.  <pre>    yath --opt foo=bar --opt baz=bat
    </pre> </dd> 
<dt>H hash-list</dt> 
<dd>Similar to the 'h' type except the key/value pair expects a comma separated list for the value, and it will be placed under the key as an arrayef.  <pre>    yath --opt foo=a,b,c --opt bar=1,2,3
    </pre> <p>The yath command obove would produce this structure:</p>  <pre>    {
        foo =&gt; ['a', 'b', 'c'],
        bar =&gt; ['1', '2', '3'],
    }
    </pre> </dd>
</dl> 
<dl> 
<dt>$class-&gt;new(title =&gt; 'my_title')</dt> 
 
<dt>$title = $opt-&gt;<b>title()</b></dt> 
<dd>You <b>MUST</b> specify either a title, or BOTH a name and field. If you only specify a title it will be used to generate the name and field. <p>If your title is 'foo-bar_baz' then your field will be 'foo_bar_baz' and your name will be '$PREFIX-foo-bar-baz'.</p> <p>Basically title is used to generate a sane field and/or name if niether are specified. For field all dashes are changed to underscores. The field is used as a key in the settings: &quot;$settings-&gt;prefix-&gt;field&quot;. For the name all underscores are changed to dashes, if the option is provided by a plugin then 'prefix-' is prepended as well. The name is used for the command line argument '--name'.</p> <p>If you do not want/like the name and field generated from a title then you can specify a name or title directly.</p> </dd> 
<dt>$class-&gt;new(name =&gt; 'my-name')</dt> 
 
<dt>$name = $opt-&gt;<b>name()</b></dt> 
<dd>You <b>MUST</b> specify either a title, or BOTH a name and field. If you only specify a title it will be used to generate the name and field. <p>This name is used as your primary command line argument. If your name is &quot;foo&quot; then your command line argument is &quot;--foo&quot;.</p> </dd> 
<dt>$class-&gt;new(field =&gt; 'my_field')</dt> 
 
<dt>$field = $opt-&gt;<b>field()</b></dt> 
<dd>You <b>MUST</b> specify either a title, or BOTH a name and field. If you only specify a title it will be used to generate the name and field. <p>The field is used in the settings hash. If your field is &quot;foo&quot; then your settings path is &quot;$setting-&gt;prefix-&gt;foo&quot;.</p> </dd>
</dl>
<p><i>OPTIONAL</i></p>
<dl> 
<dt>$class-&gt;new(action =&gt; sub ...)</dt> 
 
<dt>$coderef = $opt-&gt;<b>action()</b></dt> 
<dd> <pre>    option foo =&gt; (
        ...,
        action =&gt; sub {
            my ($prefix, $field_name, $raw_value, $normalized_value, $slot_ref, $settings, $handler, $options) = @_;
            # If no action is specified the following is all that is normally
            # done. Having an action means this is not done, so if you want the
            # value stored you must call this or similar.
            $handler-&gt;($slot, $normalized_value);
        },
    );
    </pre> </dd>
</dl> <dl> 
<dt>$prefix</dt> 
<dd>The prefix for the option, specified when the option was defined.</dd> 
<dt>$field_name</dt> 
<dd>The field for the option, specified whent the option was defined.</dd> 
<dt>$raw_value</dt> 
<dd>The value/argument provided at the command line &quot;--foo bar&quot; would give us &quot;bar&quot;. This is BEFORE any processing/normalizing is done. <p>For options that do not take arguments, or where argumentes are optional and none are provided, this will be '1'.</p> </dd> 
<dt>$normalized_value</dt> 
<dd>If a normalize callback was provided this will be the result of putting the $raw_value through the normalize callback.</dd> 
<dt>$slot_ref</dt> 
<dd>This is a scalar reference to the settings slot that holds the option value(s). <p>The default behavior when no action is specified is usually one of these:</p>  <pre>    $$slot_ref = $normalized_value;
    push @{$$slot_ref} =&gt; $normalized_value;
    </pre> <p>However, to save yourself trouble you can use the $handler instead (see below).</p> </dd> 
<dt>$settings</dt> 
<dd>The Test2::Harness::Settings instance.</dd> 
<dt>$handler</dt> 
<dd>A callback that &quot;does the right thing&quot; as far as setting the value in the settings hash. This is what is used when you do not set an action callback.  <pre>    $handler-&gt;($slot, $normalized_value);
    </pre> </dd> 
<dt>$options</dt> 
<dd>The App::Yath::Options instance this options belongs to. This is mainly useful if you have an option that may add even more options (such as the &quot;--plugin&quot; option can do). Note that if you do this you should also set the &quot;adds_options&quot; attribute to true, if you do not then the options list will not be refreshed and your new options may not show up.</dd>
</dl> 
<dl> 
<dt>$class-&gt;new(adds_options =&gt; $bool)</dt> 
 
<dt>$bool = $opt-&gt;<b>adds_options()</b></dt> 
<dd>If this is true then it means using this option could result in more options being available (example: Loading a plugin).</dd> 
<dt>$class-&gt;new(alt =&gt; ['alt1', 'alt2', ...])</dt> 
 
<dt>$arrayref = $opt-&gt;<b>alt()</b></dt> 
<dd>Provide alternative names for the option. These are aliases that can be used to achieve the same thing on the command line. This is mainly useful for backcompat if an option is renamed.</dd> 
<dt>$class-&gt;new(builds =&gt; 'My::Class')</dt> 
 
<dt>$my_class = $opt-&gt;<b>builds()</b></dt> 
<dd>If this option is used in the construction of another object (such as the group it belongs to is composed of options that translate 1-to-1 to fields in another object to build) then this can be used to specify that. The ultimate effect is that an exception will be thrown if that class does not have the correct attribute. This is a safety net to catch errors early if field names change, or are missing between this representation and the object being composed.</dd> 
<dt>$class-&gt;new(category =&gt; 'My Category')</dt> 
 
<dt>$category = $opt-&gt;<b>category()</b></dt> 
<dd>This is used to sort/display help and POD documentation for your option. If you do not provide a category it is set to 'NO CATEGORY - FIX ME'. The default value makes sure everyone knows that you do not know what you are doing :-).</dd> 
<dt>$class-&gt;new(clear_env_vars =&gt; $bool)</dt> 
 
<dt>$bool = $opt-&gt;<b>clear_env_vars()</b></dt> 
<dd>This option is only useful when paired with the &quot;env_vars&quot; attribute. <p>Example:</p>  <pre>    option foo =&gt; (
        ...
        env_vars =&gt; ['foo', 'bar', 'baz'],
        clear_env_vars =&gt; 1,
    ):
    </pre> <p>In this case you are saying option foo can be set to the value of $ENV{foo}, $ENV{bar}, or $ENV{baz} vars if any are defined. The &quot;clear_env_vars&quot; tell it to then delete the environment variables after they are used to set the option. This is useful if you want to use the env var to set an option, but do not want any tests to be able to see the env var after it is used to set the option.</p> </dd> 
<dt>$class-&gt;new(default =&gt; $scalar)</dt> 
 
<dt>$class-&gt;new(default =&gt; sub { return $default })</dt> 
 
<dt>$scalar_or_coderef = $opt-&gt;<b>default()</b></dt> 
<dd>This sets a default value for the field in the settings hash, the default is set before any command line processing is done, so if the option is never used in the command line the default value will be there. <p>Be sure to use the correct default value for your type. A scalar for 's', an arrayref for 'm', etc.</p> <p>Note, for any non-scalar type you want to use a subref to define the value:</p>  <pre>    option foo =&gt; (
        ...
        type =&gt; 'm',
        default =&gt; sub { [qw/a b c/] },
    );
    </pre> </dd> 
<dt>$class-&gt;new(description =&gt; &quot;Fe Fi Fo Fum&quot;)</dt> 
 
<dt>$multiline_string = $opt-&gt;<b>description()</b></dt> 
<dd>Description of your option. This is used in help output and POD. If you do not provide a value the default is 'NO DESCRIPTION - FIX ME'.</dd> 
<dt>$class-&gt;new(env_vars =&gt; \@LIST)</dt> 
 
<dt>$arrayref = $opt-&gt;<b>env_vars()</b></dt> 
<dd>If set, this should be an arrayref of environment variable names. If any of the environment variables are defined then the settings will be updated as though the option was provided onthe command line with that value. <p>Example:</p>  <pre>    option foo =&gt; (
        prefix =&gt; 'blah',
        type =&gt; 's',
        env_vars =&gt; ['FOO', 'BAR'],
    );
    </pre> <p>Then command line:</p>  <pre>    FOO=&quot;xxx&quot; yath test
    </pre> <p>Should be the same as</p>  <pre>    yath test --foo &quot;xxx&quot;
    </pre> <p>You can also ask to have the environment variables cleared after they are checked:</p>  <pre>    option foo =&gt; (
        prefix =&gt; 'blah',
        type =&gt; 's',
        env_vars =&gt; ['FOO', 'BAR'],
        clear_env_vars =&gt; 1, # This tells yath to clear the env vars after they
        are used.
    );
    </pre> <p>If you would like the option set to the opposite of the envarinment variable you can prefix it with a '!' character:</p>  <pre>    option foo =&gt;(
        ...
        env_vars =&gt; ['!FOO'],
    );
    </pre> <p>In this case these are equivelent:</p>  <pre>    FOO=0 yath test
    yath test --foo=1
    </pre> <p>Note that this only works when the variable is defined. If $ENV{FOO} is not defined then the variable is not used.</p> </dd> 
<dt>$class-&gt;new(from_command =&gt; 'App::Yath::Command::COMMAND')</dt> 
 
<dt>$cmd_class = $opt-&gt;<b>from_command()</b></dt> 
<dd>If your option was defined for a specific command this will be set. You do not normally set this yourself, the tools in App::Yath::Options usually handle that for you.</dd> 
<dt>$class-&gt;new(from_plugin =&gt; 'App::Yath::Plugin::PLUGIN')</dt> 
 
<dt>$plugin_class = $opt-&gt;<b>from_plugin()</b></dt> 
<dd>If your option was defined for a specific plugin this will be set. You do not normally set this yourself, the tools in App::Yath::Options usually handle that for you.</dd> 
<dt>$class-&gt;new(long_examples =&gt; [' foo', '=bar', ...])</dt> 
 
<dt>$arrayref = $opt-&gt;<b>long_examples()</b></dt> 
<dd>Used for documentation purposes. If your option takes arguments then you can give examples here. The examples should not include the option itself, so &quot;--foo bar&quot; would be wrong, you should just do &quot; bar&quot;.</dd> 
<dt>$class-&gt;new(negate =&gt; sub { ... })</dt> 
 
<dt>$coderef = $opt-&gt;<b>negate()</b></dt> 
<dd>If you want a custom handler for negation &quot;--no-OPT&quot; you can provide one here.  <pre>    option foo =&gt; (
        ...
        negate =&gt; sub {
            my ($prefix, $field, $slot, $settings, $options) = @_;
            ...
        },
    );
    </pre> <p>The variables are the same as those in the &quot;action&quot; callback.</p> </dd> 
<dt>$class-&gt;new(normalize =&gt; sub { ... })</dt> 
 
<dt>$coderef = $opt-&gt;<b>normalize()</b></dt> 
<dd>The normalize attribute holds a callback sub that takes the raw value as input and returns the normalized form.  <pre>    option foo =&gt; (
        ...,
        normalize =&gt; sub {
            my $raw = shift;
            ...
            return $norm;
        },
    );
    </pre> </dd> 
<dt>$class-&gt;new(pre_command =&gt; $bool)</dt> 
 
<dt>$bool = $opt-&gt;<b>pre_command()</b></dt> 
<dd>Options are either command-specific, or pre-command. Pre-command options are ones yath processes even if it has not determined what comamnd is being used. Good examples are &quot;--dev-lib&quot; and &quot;--plugin&quot;.  <pre>    yath --pre-command-opt COMMAND --command-opt
    </pre> <p>Most of the time this should be false, very few options qualify as pre-command.</p> </dd> 
<dt>$class-&gt;new(pre_process =&gt; sub { ... })</dt> 
 
<dt>$coderef = $opt-&gt;<b>pre_process()</b></dt> 
<dd>This is essentially a BEGIN block for options. This callback is called as soon as the option is parsed from the command line, well before the value is normalized and added to settings. A good use for this is if your option needs to inject additional App::Yath::Option instances into the App::Yath::Options instance.  <pre>    option foo =&gt; (
        ...
        pre_process =&gt; sub {
            my %params = @_;
            my $opt     = $params{opt};
            my $options = $params{options};
            my $action  = $params{action};
            my $type    = $params{type};
            my $val     = $params{val};
            ...;
        },
    );
    </pre> <p>Explanation of paremeters:</p> </dd>
</dl> <dl> 
<dt>$params{opt}</dt> 
<dd>The op instance</dd> 
<dt>$params{options}</dt> 
<dd>The App::Yath::Options instance.</dd> 
<dt>$params{action}</dt> 
<dd>A string, usually either &quot;handle&quot; or &quot;handle_negation&quot;</dd> 
<dt>$params{type}</dt> 
<dd>A string, usually &quot;pre-command&quot; or &quot;command ($CLASS)&quot; where the second has the command package in the parentheses.</dd> 
<dt>$params{val}</dt> 
<dd>The value being set, if any. For options that do not take arguments, or in the case of negation this key may not exist.</dd>
</dl> 
<dl> 
<dt>$class-&gt;new(short =&gt; $single_character_string)</dt> 
 
<dt>$single_character_string = $opt-&gt;<b>short()</b></dt> 
<dd>If you want your option to be usable as a short option (single character, single dash &quot;-X&quot;) then you can provide the character to use here. If the option does not require an argument then it can be used along with other no-argument short options: &quot;-xyz&quot; would be equivilent to &quot;-x -y -z&quot;. <p>There are only so many single-characters available, so options are restricted to picking only 1.</p> <p><b>Please note:</b> Yath reserves the right to add any single-character short options in the main distribution, if they conflict with third party plugins/commands then the third party must adapt and change its options. As such it is not recommended to use any short options in third party addons.</p> </dd> 
<dt>$class-&gt;new(short_examples =&gt; [' foo', ...])</dt> 
 
<dt>$arrayref = $opt-&gt;<b>short_examples()</b></dt> 
<dd>Used for documentation purposes. If your option takes arguments then you can give examples here. The examples should not include the option itself, so &quot;-f bar&quot; would be wrong, you should just do &quot; bar&quot;. <p>This attribute is not used if you do not provide a &quot;short&quot; attribute.</p> </dd> 
<dt>$class-&gt;new(trace =&gt; [$package, $file, $line])</dt> 
 
<dt>$arrayref = $opt-&gt;<b>trace()</b></dt> 
<dd>This is almost always auto-populated for you via caller(). It should be an arrayref with a package, filename and line number. This is used if there is a conflict between parameter names and/or short options. If such a situation arises the file/line number of all conflicting options will be reported so it can be fixed.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$bool = $opt-&gt;<b>allows_arg()</b></dt> 
<dd>True if arguments can be provided to the option (based on type). This does not mean the option MUST accept arguments. 'D' type options can accept arguments, but can also be used without arguments.</dd> 
<dt>$bool = $opt-&gt;applicable($options)</dt> 
<dd>If an option provides an applicability callback this will use it to determine if the option is applicable given the App::Yath::Options instance. <p>If no callback was provided then this returns true.</p> </dd> 
<dt>$character = $opt-&gt;canon_type($type_name)</dt> 
<dd>Given a long alias for an option type this will return the single-character canonical name. This will return undef for any unknown strings. This will not translate single character names to themselves, so &quot;$opt-&gt;canon_type('s')&quot; will return undef while &quot;$opt-&gt;canon_type('string')&quot; will return 's'.</dd> 
<dt>$val = $opt-&gt;<b>get_default()</b></dt> 
<dd>This will return the proper default value for the option. If a custom default was provided it will be returned, otherwise the correct generic default for the option type will be used. <p>Here is a snippet showing the defaults for types:</p>  <pre>    # First check env vars and return any values from there
    ...
    # Then check for a custom default and use it.
    ...
    return 0
        if $self-&gt;{+TYPE} eq 'c'
        || $self-&gt;{+TYPE} eq 'b';
    return []
        if $self-&gt;{+TYPE} eq 'm'
        || $self-&gt;{+TYPE} eq 'D';
    return {}
        if $self-&gt;{+TYPE} eq 'h'
        || $self-&gt;{+TYPE} eq 'H';
    # All others get undef
    return undef;
    </pre> </dd> 
<dt>$val $opt-&gt;get_normalized($raw)</dt> 
<dd>This converts a raw value to a normalized one. If a custom &quot;normalize&quot; attribute was set then it will be used, otherwise it is normalized in accordance to the type. <p>This is where booleans are turned into 0 or 1, hashes are split, hash-lists are split further, etc.</p> </dd> 
<dt>$opt-&gt;handle($raw, $settings, $options, $list)</dt> 
<dd>This method handles setting the value in $settings. You should not normally need to call this yourself.</dd> 
<dt>$opt-&gt;<b>handle_negation()</b></dt> 
<dd>This method is used to handle a negated option. You should not normally need to call this yourself.</dd> 
<dt>@list = $opt-&gt;<b>long_args()</b></dt> 
<dd>Returns the name and any aliases.</dd> 
<dt>$ref = $opt-&gt;option_slot($settings)</dt> 
<dd>Get the settings-&gt;prefix-&gt;field reference. This creates the setting field if necessary.</dd> 
<dt>$bool = $opt-&gt;<b>requires_arg()</b></dt> 
<dd>Returns true if this option requires an argument when used.</dd> 
<dt>$string = $opt-&gt;<b>trace_string()</b></dt> 
<dd>return a string like &quot;somefile.pm line 42&quot; based on where the option was defined.</dd> 
<dt>$bool = $opt-&gt;valid_type($character)</dt> 
<dd>Check if a single character type is valid.</dd>
</dl> <h3>DOCUMENTATION GENERATION</h3>
<dl> 
<dt>$string = $opt-&gt;<b>cli_docs()</b></dt> 
<dd>Get the option documentation in a format that works for the &quot;yath help COMMAND&quot; command.</dd> 
<dt>$string = $opt-&gt;<b>pod_docs()</b></dt> 
<dd>Get the option documentation in POD format.  <pre>    =item ....
    .. option details ...
    </pre> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
