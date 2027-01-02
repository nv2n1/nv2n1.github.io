---
title: "Getopt::Yath::Tutorial(3)"
name: "getopt-yath-tutorial"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-tutorial/"
description: "Getopt::Yath::Tutorial – A step-by-step guide to using Getopt::Yath"
---

<p>Getopt::Yath::Tutorial – A step-by-step guide to using Getopt::Yath</p> <h2>DESCRIPTION</h2>
<p>This tutorial walks you through using Getopt::Yath to handle command-line options in your Perl scripts and modules. It starts with simple examples and builds up to advanced features.</p> <h2>YOUR FIRST SCRIPT</h2>
<p>Here is the simplest useful script with Getopt::Yath:</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Getopt::Yath;
    option_group {group =&gt; 'my', category =&gt; 'My Options'} =&gt; sub {
        option name =&gt; (
            type        =&gt; 'Scalar',
            description =&gt; 'Your name',
        );
    };
    my $state = parse_options(\@ARGV);
    my $settings = $state-&gt;settings;
    print &quot;Hello, &quot; . ($settings-&gt;my-&gt;name // 'World') . &quot;!\n&quot;;
</pre>
<p>Run it:</p>

<pre>    $ perl hello.pl --name Bob
    Hello, Bob!
    $ perl hello.pl
    Hello, World!
</pre> <h3>What just happened?</h3>
<p>&quot;use Getopt::Yath&quot; exports several functions into your package:</p>
<dl> 
<dt>option</dt> 
<dd>Define a single command-line option with a name and specification.</dd> 
<dt>option_group</dt> 
<dd>Set shared attributes (group, category, prefix, etc.) for a block of options.</dd> 
<dt>parse_options</dt> 
<dd>Process an arrayref of command-line arguments and return a state hashref with settings, remaining args, skipped items, and more.</dd> 
<dt>include_options</dt> 
<dd>Import option definitions from another module that also uses Getopt::Yath.</dd> 
<dt>option_post_process</dt> 
<dd>Register a callback to run after all options have been parsed, for cross-option validation or fixups.</dd> 
<dt>options</dt> 
<dd>Return the Getopt::Yath::Instance object that holds all defined options. Used for generating help and documentation output.</dd> 
<dt>category_sort_map</dt> 
<dd>Control the display order of option categories in help output.</dd>
</dl>
<p>Every option needs a <b>group</b> (the key under which it appears in settings) and a <b>type</b> (how it parses arguments). The <b>category</b> is a human-readable label used for help output.</p> <h2>OPTION GROUPS</h2>
<p>&quot;option_group&quot; lets you set shared attributes for a block of options so you don't have to repeat yourself:</p>

<pre>    option_group {group =&gt; 'server', category =&gt; 'Server Options'} =&gt; sub {
        option host =&gt; (
            type        =&gt; 'Scalar',
            default     =&gt; 'localhost',
            description =&gt; 'Hostname to bind to',
        );
        option port =&gt; (
            type        =&gt; 'Scalar',
            short       =&gt; 'p',
            default     =&gt; 8080,
            description =&gt; 'Port to listen on',
        );
        option verbose =&gt; (
            type        =&gt; 'Bool',
            short       =&gt; 'v',
            description =&gt; 'Enable verbose output',
        );
    };
    my $state = parse_options(\@ARGV);
    my $settings = $state-&gt;settings;
    printf &quot;Starting server on %s:%s\n&quot;,
        $settings-&gt;server-&gt;host,
        $settings-&gt;server-&gt;port;
</pre>
<p>Every option declared inside this block inherits &quot;group =&gt; 'server'&quot; and &quot;category =&gt; 'Server Options'&quot;. The parsed values are accessed via &quot;$settings-&gt;server-&gt;host&quot;, &quot;$settings-&gt;server-&gt;port&quot;, etc.</p> <h2>OPTION TYPES</h2>
<p>Getopt::Yath provides a rich set of option types. Here they are from simplest to most specialized.</p> <h3>Bool</h3>
<p>A simple on/off flag. No argument needed.</p>

<pre>    option verbose =&gt; (
        type        =&gt; 'Bool',
        short       =&gt; 'v',
        default     =&gt; 0,
        description =&gt; 'Enable verbose output',
    );
</pre>
<p>Usage:</p>

<pre>    --verbose       # turns it on (1)
    -v              # same thing
    --no-verbose    # turns it off (0)
</pre> <h3>Scalar</h3>
<p>Takes exactly one value.</p>

<pre>    option output =&gt; (
        type        =&gt; 'Scalar',
        short       =&gt; 'o',
        description =&gt; 'Output file path',
    );
</pre>
<p>Usage:</p>

<pre>    --output results.txt
    --output=results.txt
    -o results.txt
    -o=results.txt
    -oresults.txt       # short form allows value directly after flag
    --no-output         # clears the value (sets to undef)
</pre> <h3>Count</h3>
<p>An incrementing counter. Each use bumps the value by one.</p>

<pre>    option verbosity =&gt; (
        type        =&gt; 'Count',
        short       =&gt; 'v',
        initialize  =&gt; 0,
        description =&gt; 'Increase verbosity level',
    );
</pre>
<p>Usage:</p>

<pre>    -v          # 1
    -vvv        # 3 (short flags can be stacked)
    --verbosity # 1
    -v -v -v    # 3
    -v=5        # explicitly set to 5
    --no-verbosity  # reset to 0
</pre> <h3>List</h3>
<p>Collects multiple values into an arrayref. Can be specified multiple times.</p>

<pre>    option include =&gt; (
        type        =&gt; 'List',
        short       =&gt; 'I',
        description =&gt; 'Add a directory to the include path',
    );
</pre>
<p>Usage:</p>

<pre>    -I lib -I blib/lib
    --include lib --include blib/lib
    --no-include    # empties the list
</pre>
<p>Lists also accept JSON arrays:</p>

<pre>    --include '[&quot;lib&quot;,&quot;blib/lib&quot;]'
</pre>
<p><i>Splitting values</i></p>
<p>Use &quot;split_on&quot; to allow comma-separated (or other delimiter) values:</p>

<pre>    option tags =&gt; (
        type        =&gt; 'List',
        split_on    =&gt; ',',
        description =&gt; 'Comma-separated list of tags',
    );
    # --tags foo,bar,baz   =&gt;   ['foo', 'bar', 'baz']
</pre> <h3>Map</h3>
<p>Collects key=value pairs into a hashref. Can be specified multiple times.</p>

<pre>    option env_var =&gt; (
        type        =&gt; 'Map',
        short       =&gt; 'E',
        alt         =&gt; ['env-var'],
        description =&gt; 'Set an environment variable',
    );
</pre>
<p>Usage:</p>

<pre>    -E HOME=/tmp -E USER=test
    --env-var HOME=/tmp
    --env-var '{&quot;HOME&quot;:&quot;/tmp&quot;,&quot;USER&quot;:&quot;test&quot;}'   # JSON also works
    --no-env-var    # empties the hash
</pre>
<p>Like List, Map supports &quot;split_on&quot; for multiple pairs in one argument, and &quot;key_on&quot; to change the key/value delimiter (default is &quot;=&quot;).</p> <h3>Auto</h3>
<p>A scalar option with an autofill value. &quot;--opt&quot; uses the autofill value, &quot;--opt=val&quot; uses the provided value. <b>Does not</b> support &quot;--opt val&quot; (the space-separated form), because without a required argument the next token is ambiguous.</p>

<pre>    option coverage =&gt; (
        type        =&gt; 'Auto',
        autofill    =&gt; '-silent,1',
        description =&gt; 'Enable coverage; optionally provide Devel::Cover args',
        long_examples  =&gt; ['', '=-silent,1'],
    );
</pre>
<p>Usage:</p>

<pre>    --coverage          # uses autofill: &quot;-silent,1&quot;
    --coverage=-db,cov  # uses the provided value
    --no-coverage       # clears
</pre> <h3>AutoList</h3>
<p>Combines Auto and List. &quot;--opt&quot; adds the autofill values to the list. &quot;--opt=val&quot; adds a specific value.</p>

<pre>    option plugins =&gt; (
        type        =&gt; 'AutoList',
        autofill    =&gt; sub { qw/Foo Bar/ },
        description =&gt; 'Plugins to load (defaults to Foo and Bar)',
    );
</pre>
<p>Usage:</p>

<pre>    --plugins           # adds 'Foo' and 'Bar'
    --plugins=Baz       # adds 'Baz'
    --no-plugins        # empties the list
</pre> <h3>AutoMap</h3>
<p>Combines Auto and Map. &quot;--opt&quot; adds the autofill key/value pairs. &quot;--opt=key=val&quot; adds a specific pair.</p>

<pre>    option defaults =&gt; (
        type        =&gt; 'AutoMap',
        autofill    =&gt; sub { timeout =&gt; 30, retries =&gt; 3 },
        description =&gt; 'Default settings',
    );
</pre>
<p>Usage:</p>

<pre>    --defaults              # adds {timeout =&gt; 30, retries =&gt; 3}
    --defaults=color=red    # adds {color =&gt; 'red'}
    --no-defaults           # empties the hash
</pre> <h3>PathList</h3>
<p>Like List, but values containing wildcards are expanded using <b>glob()</b>.</p>

<pre>    option test_files =&gt; (
        type        =&gt; 'PathList',
        split_on    =&gt; ',',
        description =&gt; 'Test files to run (globs allowed)',
    );
</pre>
<p>Usage:</p>

<pre>    --test-files 't/*.t'
    --test-files t/foo.t,t/bar.t
    --test-files 'lib/**/*.pm'
</pre> <h3>AutoPathList</h3>
<p>Combines AutoList and PathList. &quot;--opt&quot; adds autofill paths, &quot;--opt=glob&quot; expands the glob.</p>

<pre>    option dev_libs =&gt; (
        type        =&gt; 'AutoPathList',
        short       =&gt; 'D',
        name        =&gt; 'dev-lib',
        autofill    =&gt; sub { 'lib', 'blib/lib', 'blib/arch' },
        description =&gt; 'Add dev library paths (default: lib, blib/lib, blib/arch)',
    );
</pre>
<p>Usage:</p>

<pre>    -D              # adds lib, blib/lib, blib/arch
    -D=lib          # adds just lib
    -D='lib/*'      # adds all matches
</pre> <h3>BoolMap</h3>
<p>Matches a pattern of options dynamically, building a hash of boolean values. Requires a &quot;pattern&quot; attribute with a capture group.</p>

<pre>    option features =&gt; (
        type        =&gt; 'BoolMap',
        pattern     =&gt; qr/feature-(.+)/,
        description =&gt; 'Toggle features on or off',
    );
</pre>
<p>Usage:</p>

<pre>    --feature-color         # {color =&gt; 1}
    --feature-unicode       # {unicode =&gt; 1}
    --no-feature-color      # {color =&gt; 0}
</pre>
<p>The pattern is embedded into &quot;qr/^--(no-)?$pattern$/&quot; automatically. Each captured key gets a true or false value depending on the &quot;--no-&quot; prefix.</p> <h2>COMMON OPTION ATTRIBUTES</h2>
<p>These attributes work across all option types.</p> <h3>short</h3>
<p>A single-character alias for the option:</p>

<pre>    option jobs =&gt; (
        type  =&gt; 'Scalar',
        short =&gt; 'j',
        ...
    );
    # -j4   --jobs 4   --jobs=4   -j 4
</pre> <h3>alt and alt_no</h3>
<p>Alternate long names for the option:</p>

<pre>    option use_stream =&gt; (
        type   =&gt; 'Bool',
        alt    =&gt; ['stream'],       # --stream also works
        alt_no =&gt; ['TAP'],          # --TAP is equivalent to --no-use-stream
        description =&gt; 'Use streaming format instead of TAP',
    );
</pre> <h3>prefix</h3>
<p>Adds a prefix to the option name. Especially useful in option groups:</p>

<pre>    option_group {group =&gt; 'db', category =&gt; 'Database', prefix =&gt; 'db'} =&gt; sub {
        option host =&gt; (
            type =&gt; 'Scalar',
            description =&gt; 'Database host',
        );
        option port =&gt; (
            type    =&gt; 'Scalar',
            default =&gt; 5432,
            description =&gt; 'Database port',
        );
    };
    # --db-host myhost --db-port 3306
</pre>
<p>The values are still accessed as &quot;$settings-&gt;db-&gt;host&quot; and &quot;$settings-&gt;db-&gt;port&quot; -- the prefix only affects the command-line form.</p> <h3>field and name</h3>
<p>By default, the option title determines both the field name (underscores) and the CLI name (dashes). You can override either:</p>

<pre>    option test_args =&gt; (
        type  =&gt; 'List',
        field =&gt; 'args',        # $settings-&gt;tests-&gt;args (not test_args)
        alt   =&gt; ['test-arg'],
        ...
    );
</pre> <h3>default</h3>
<p>A value used when the option is not provided on the command line and not set via an environment variable:</p>

<pre>    option timeout =&gt; (
        type    =&gt; 'Scalar',
        default =&gt; 60,
        description =&gt; 'Timeout in seconds',
    );
    # Can also be a coderef:
    option search =&gt; (
        type    =&gt; 'PathList',
        default =&gt; sub { './t', './t2' },
        ...
    );
</pre> <h3>initialize</h3>
<p>Set an initial value before parsing begins. This differs from &quot;default&quot; in that &quot;default&quot; is applied after parsing if the option was never set, while &quot;initialize&quot; sets a starting value that can then be modified by command-line arguments.</p>

<pre>    option verbosity =&gt; (
        type       =&gt; 'Count',
        initialize =&gt; 0,
        ...
    );
</pre> <h2>ENVIRONMENT VARIABLES</h2> <h3>from_env_vars</h3>
<p>Read an option's initial value from environment variables. The first one that is defined wins:</p>

<pre>    option verbose =&gt; (
        type          =&gt; 'Bool',
        from_env_vars =&gt; ['MYAPP_VERBOSE', 'VERBOSE'],
        description   =&gt; 'Enable verbose output',
    );
</pre>
<p>Prefix a variable with &quot;!&quot; to negate its value:</p>

<pre>    option quiet =&gt; (
        type          =&gt; 'Bool',
        from_env_vars =&gt; ['!VERBOSE'],     # quiet = true when VERBOSE is false
        description   =&gt; 'Suppress output',
    );
</pre> <h3>set_env_vars</h3>
<p>Set environment variables after parsing is complete (Bool, Scalar, Count, and Auto types only):</p>

<pre>    option cover =&gt; (
        type          =&gt; 'Auto',
        autofill      =&gt; '-silent,1',
        from_env_vars =&gt; ['T2_DEVEL_COVER'],
        set_env_vars  =&gt; ['T2_DEVEL_COVER'],
        description   =&gt; 'Enable Devel::Cover',
    );
</pre>
<p>The &quot;!&quot; prefix also works here for inverted env vars.</p> <h3>clear_env_vars</h3>
<p>Clear specified environment variables after parsing:</p>

<pre>    option token =&gt; (
        type           =&gt; 'Scalar',
        from_env_vars  =&gt; ['AUTH_TOKEN'],
        clear_env_vars =&gt; ['AUTH_TOKEN'],    # don't leak to child processes
        description    =&gt; 'Auth token (cleared from env after reading)',
    );
</pre> <h2>NORMALIZE AND TRIGGER</h2> <h3>normalize</h3>
<p>Transform a value as it is parsed:</p>

<pre>    option module =&gt; (
        type      =&gt; 'Scalar',
        normalize =&gt; sub {
            my ($val) = @_;
            $val =~ s/-/::/g;      # Allow Foo-Bar instead of Foo::Bar
            return $val;
        },
        description =&gt; 'Module name',
    );
    # --module Foo-Bar  =&gt;  &quot;Foo::Bar&quot;
</pre>
<p>For List and Map types, normalize is called on each value individually.</p> <h3>trigger</h3>
<p>A callback invoked whenever the option is set or cleared from the command line. Triggers do <b>not</b> fire for defaults, autofill, or initialization.</p>

<pre>    option input_file =&gt; (
        type    =&gt; 'Scalar',
        trigger =&gt; sub {
            my $opt    = shift;
            my %params = @_;
            return unless $params{action} eq 'set';
            my ($file) = @{$params{val}};
            die &quot;File not found: $file\n&quot; unless -f $file;
        },
        description =&gt; 'Input file',
    );
</pre>
<p>The %params hash contains:</p>

<pre>    action   =&gt; 'set' or 'clear'
    val      =&gt; \@values (arrayref, even for scalars)
    ref      =&gt; \$field_ref
    state    =&gt; $parse_state
    options  =&gt; $instance
    settings =&gt; $settings
    group    =&gt; $group
</pre> <h2>ALLOWED VALUES</h2>
<p>Restrict what values an option will accept:</p>

<pre>    option format =&gt; (
        type           =&gt; 'Scalar',
        allowed_values =&gt; [qw/json csv xml/],
        description    =&gt; 'Output format',
    );
    # --format json   # ok
    # --format yaml   # dies: Invalid value
</pre>
<p>&quot;allowed_values&quot; can be an arrayref, a regex, or a coderef:</p>

<pre>    allowed_values =&gt; qr/^\d+$/,            # must be numeric
    allowed_values =&gt; sub { $_[1] &gt; 0 },    # must be positive
</pre>
<p>Use &quot;allowed_values_text&quot; to customize the help message:</p>

<pre>    allowed_values_text =&gt; 'json, csv, or xml',
</pre> <h2>PARSING OPTIONS</h2>
<p>The &quot;parse_options&quot; function is how you process command-line arguments. It returns a state hashref with all the parsed data.</p> <h3>Basic parsing</h3>
<pre>    my $state = parse_options(\@ARGV);
    my $settings = $state-&gt;settings;     # Getopt::Yath::Settings object
    my $remains  = $state-&gt;remains;      # args after a stop token
    my $skipped  = $state-&gt;skipped;      # skipped non-options
    my $stop     = $state-&gt;stop;         # what token stopped parsing
    my $env      = $state-&gt;env;          # env vars that were/would be set
    my $cleared  = $state-&gt;cleared;      # options cleared via --no-opt
    my $modules  = $state-&gt;modules;      # modules whose options were used
</pre> <h3>Stops</h3>
<p>Use &quot;stops&quot; to stop parsing at certain tokens. This is most commonly used for &quot;--&quot;:</p>

<pre>    my $state = parse_options(\@ARGV,
        stops =&gt; ['--'],
    );
    # perl script.pl --verbose -- --not-an-option foo bar
    #   $state-&gt;stop    = '--'
    #   $state-&gt;remains = ['--not-an-option', 'foo', 'bar']
</pre>
<p>You can define multiple stop tokens. &quot;::&quot; is commonly used as a separator for passing arguments through to tests:</p>

<pre>    my $state = parse_options(\@ARGV,
        stops =&gt; ['--', '::'],
    );
    # perl script.pl --verbose :: --some-test-arg
    #   $state-&gt;stop    = '::'
    #   $state-&gt;remains = ['--some-test-arg']
</pre> <h3>Handling non-options</h3>
<p>By default, encountering a non-option (something not starting with &quot;-&quot;) throws an error. You can change this:</p>

<pre>    # Skip non-options (collect them)
    my $state = parse_options(\@ARGV,
        skip_non_opts =&gt; 1,
    );
    my @files = @{$state-&gt;skipped};
    # Stop at first non-option
    my $state = parse_options(\@ARGV,
        stop_at_non_opts =&gt; 1,
    );
    # $state-&gt;stop = the non-option that caused the stop
    # $state-&gt;remains = everything after it
</pre> <h3>Handling invalid options</h3>
<p>Similarly, you can control what happens with unrecognized options:</p>

<pre>    # Skip invalid options
    my $state = parse_options(\@ARGV,
        skip_invalid_opts =&gt; 1,
    );
    # Stop at invalid options
    my $state = parse_options(\@ARGV,
        stop_at_invalid_opts =&gt; 1,
    );
</pre> <h3>Suppressing env var side effects</h3>
<p>Prevent parse_options from modifying %ENV:</p>

<pre>    my $state = parse_options(\@ARGV,
        no_set_env =&gt; 1,
    );
    # $state-&gt;env still shows what would have been set
</pre> <h3>Argument groups</h3>
<p>Argument groups let you collect arguments between delimiter tokens into an arrayref. This is useful for passing structured groups of values:</p>

<pre>    my $state = parse_options(\@ARGV,
        groups =&gt; { ':{' =&gt; '}:' },
    );
    # perl script.pl --opt :{ arg1 arg2 arg3 }:
    # The :{ ... }: group is collected as ['arg1', 'arg2', 'arg3']
</pre>
<p>Groups can be used as option values or as standalone arguments (which end up in &quot;skipped&quot; when &quot;skip_non_opts&quot; is enabled).</p> <h2>GENERATING HELP OUTPUT</h2> <h3>CLI help</h3>
<pre>    sub show_help {
        print options()-&gt;docs('cli');
    }
</pre>
<p>This produces formatted terminal output with ANSI colors (when available), organized by category.</p> <h3>POD documentation</h3>
<pre>    sub show_pod {
        print options()-&gt;docs('pod', head =&gt; 2);
    }
</pre>
<p>This produces POD markup suitable for embedding in your module's documentation. The &quot;head&quot; parameter controls the heading level (e.g., &quot;=head2&quot;).</p> <h3>Controlling category order</h3>
<p>By default, categories are sorted alphabetically. Use &quot;category_sort_map&quot; to control the order:</p>

<pre>    category_sort_map(
        'General Options' =&gt; 1,
        'Server Options'  =&gt; 2,
        'Debug Options'   =&gt; 3,
    );
</pre>
<p>Lower values appear first.</p> <h2>REUSABLE OPTION LIBRARIES</h2>
<p>You can define options in a module and include them elsewhere. This lets you build composable option sets.</p> <h3>Defining an option library</h3>
<pre>    package My::Options::Database;
    use strict;
    use warnings;
    use Getopt::Yath;
    option_group {group =&gt; 'db', category =&gt; 'Database Options'} =&gt; sub {
        option host =&gt; (
            type    =&gt; 'Scalar',
            default =&gt; 'localhost',
            description =&gt; 'Database hostname',
        );
        option port =&gt; (
            type    =&gt; 'Scalar',
            default =&gt; 5432,
            description =&gt; 'Database port',
        );
        option name =&gt; (
            type        =&gt; 'Scalar',
            description =&gt; 'Database name',
        );
    };
    1;
</pre> <h3>Including options from another module</h3>
<pre>    package My::App;
    use strict;
    use warnings;
    use Getopt::Yath;
    include_options('My::Options::Database');
    option_group {group =&gt; 'app', category =&gt; 'App Options'} =&gt; sub {
        option debug =&gt; (
            type        =&gt; 'Bool',
            description =&gt; 'Debug mode',
        );
    };
    my $state = parse_options(\@ARGV);
    # $state-&gt;settings-&gt;db-&gt;host, -&gt;db-&gt;port, etc.
    # $state-&gt;settings-&gt;app-&gt;debug
</pre> <h3>Selective inclusion</h3>
<p>You can include only specific options from a library:</p>

<pre>    include_options(
        'My::Options::Database' =&gt; [qw/host port/],
    );
</pre>
<p>Only the &quot;host&quot; and &quot;port&quot; options will be included; &quot;name&quot; will be excluded.</p> <h2>POST-PROCESSING</h2>
<p>&quot;option_post_process&quot; registers a callback that runs after all options have been parsed but before environment variables are set. This is useful for validation that depends on multiple options:</p>

<pre>    option_post_process sub {
        my ($instance, $state) = @_;
        my $settings = $state-&gt;settings;
        my $server   = $settings-&gt;server;
        if ($server-&gt;ssl &amp;&amp; !$server-&gt;cert_file) {
            die &quot;--ssl requires --cert-file\n&quot;;
        }
    };
</pre> <h3>Weighted post-processors</h3>
<p>The first argument is a weight that controls execution order (lower runs first, default is 0):</p>

<pre>    option_post_process 10 =&gt; sub {
        my ($instance, $state) = @_;
        # Runs after weight-0 post-processors
    };
</pre> <h3>Conditional post-processors</h3>
<p>An optional &quot;applicable&quot; coderef controls whether the post-processor runs:</p>

<pre>    option_post_process 0 =&gt; sub { ... if server group exists ... } =&gt; sub {
        my ($instance, $state) = @_;
        ...
    };
</pre>
<p>If used inside an &quot;option_group&quot; block, the group's &quot;applicable&quot; is inherited automatically.</p> <h2>DYNAMIC OPTIONS WITH mod_adds_options</h2>
<p>Some options specify a module name whose options should be dynamically loaded when the option is used:</p>

<pre>    option runner_class =&gt; (
        type             =&gt; 'Scalar',
        name             =&gt; 'runner',
        field            =&gt; 'class',
        default          =&gt; 'My::Runner',
        mod_adds_options =&gt; 1,
        normalize        =&gt; sub { fqmod($_[0], 'My::Runner') },
        description      =&gt; 'Runner class to use',
    );
</pre>
<p>When &quot;--runner=My::Custom::Runner&quot; is specified, the module is loaded, and if it has an options() method, those options are included into the current instance. This allows plugins and extensions to contribute their own command-line options.</p> <h2>APPLICABILITY</h2>
<p>Options can be conditionally shown/hidden based on runtime state:</p>

<pre>    option reloader =&gt; (
        type       =&gt; 'Auto',
        autofill   =&gt; 'My::Reloader',
        applicable =&gt; sub {
            my ($opt, $options, $settings) = @_;
            return $settings-&gt;runner-&gt;preloads &amp;&amp; @{$settings-&gt;runner-&gt;preloads};
        },
        description =&gt; 'Module reloader (only available with preloads)',
    );
</pre>
<p>When &quot;applicable&quot; returns false, the option is excluded from parsing and documentation.</p> <h2>THE SETTINGS OBJECT</h2>
<p>The &quot;$state-&gt;settings&quot; value is a Getopt::Yath::Settings object. Groups are accessed as methods:</p>

<pre>    $settings-&gt;server-&gt;host;
    $settings-&gt;db-&gt;port;
</pre>
<p>Useful methods:</p>

<pre>    # Check if a group exists
    if ($settings-&gt;check_group('server')) { ... }
    # Safe access with a default
    my $val = $settings-&gt;maybe('server', 'host', 'localhost');
</pre> <h2>COMPLETE EXAMPLE</h2>
<p>Here is a complete script demonstrating many features together:</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Getopt::Yath;
    option_group {group =&gt; 'app', category =&gt; 'Application Options'} =&gt; sub {
        option verbose =&gt; (
            type          =&gt; 'Count',
            short         =&gt; 'v',
            initialize    =&gt; 0,
            from_env_vars =&gt; ['MYAPP_VERBOSE'],
            set_env_vars  =&gt; ['MYAPP_VERBOSE'],
            description   =&gt; 'Increase verbosity (-v, -vv, -vvv)',
        );
        option config =&gt; (
            type        =&gt; 'Scalar',
            short       =&gt; 'c',
            description =&gt; 'Path to config file',
            trigger     =&gt; sub {
                my $opt    = shift;
                my %params = @_;
                return unless $params{action} eq 'set';
                my ($file) = @{$params{val}};
                die &quot;Config file not found: $file\n&quot; unless -f $file;
            },
        );
        option output_format =&gt; (
            type           =&gt; 'Scalar',
            short          =&gt; 'f',
            default        =&gt; 'json',
            allowed_values =&gt; [qw/json csv xml/],
            description    =&gt; 'Output format',
        );
        option tags =&gt; (
            type        =&gt; 'List',
            short       =&gt; 't',
            split_on    =&gt; ',',
            description =&gt; 'Tags to apply (comma-separated)',
        );
        option env_vars =&gt; (
            type        =&gt; 'Map',
            short       =&gt; 'E',
            description =&gt; 'Extra environment variables (KEY=VAL)',
        );
        option dry_run =&gt; (
            type        =&gt; 'Bool',
            short       =&gt; 'n',
            default     =&gt; 0,
            description =&gt; 'Dry run, do not make changes',
        );
    };
    option_group {group =&gt; 'files', category =&gt; 'File Options'} =&gt; sub {
        option include =&gt; (
            type        =&gt; 'PathList',
            short       =&gt; 'I',
            description =&gt; 'Files to include (globs allowed)',
        );
    };
    category_sort_map(
        'Application Options' =&gt; 1,
        'File Options'        =&gt; 2,
    );
    option_post_process sub {
        my ($instance, $state) = @_;
        my $settings = $state-&gt;settings;
        if ($settings-&gt;app-&gt;dry_run &amp;&amp; $settings-&gt;app-&gt;verbose &lt; 1) {
            warn &quot;Note: --dry-run without --verbose; enabling verbose=1\n&quot;;
            $settings-&gt;app-&gt;option(verbose =&gt; 1);
        }
    };
    # Show help if requested
    if (grep { $_ eq '--help' || $_ eq '-h' } @ARGV) {
        print options()-&gt;docs('cli');
        exit 0;
    }
    my $state = parse_options(\@ARGV,
        stops         =&gt; ['--', '::'],
        skip_non_opts =&gt; 1,
    );
    my $settings = $state-&gt;settings;
    printf &quot;Verbosity: %d\n&quot;, $settings-&gt;app-&gt;verbose;
    printf &quot;Format: %s\n&quot;,    $settings-&gt;app-&gt;output_format;
    printf &quot;Dry run: %s\n&quot;,   $settings-&gt;app-&gt;dry_run ? 'yes' : 'no';
    if (my $tags = $settings-&gt;app-&gt;tags) {
        printf &quot;Tags: %s\n&quot;, join(', ', @$tags) if @$tags;
    }
    if (my @files = @{$state-&gt;skipped}) {
        printf &quot;Files: %s\n&quot;, join(', ', @files);
    }
    if ($state-&gt;stop) {
        printf &quot;Stopped at: %s\n&quot;, $state-&gt;stop;
        printf &quot;Remaining: %s\n&quot;, join(' ', @{$state-&gt;remains});
    }
</pre> <h2>ADVANCED: MULTI-STAGE PARSING WITH SUBCOMMANDS</h2>
<p>Many tools follow a &quot;script [GLOBAL OPTIONS] subcommand [COMMAND OPTIONS]&quot; pattern, where the script has its own set of options, a subcommand name, and then the subcommand has its own options. Getopt::Yath supports this through multi-stage parsing: parse the global options first (stopping at the subcommand), then load the subcommand and parse its options from the remaining arguments.</p> <h3>Step 1: Define global options</h3>
<p>Create a package for your script-level options.</p>

<pre>    package My::CLI;
    use strict;
    use warnings;
    use Getopt::Yath;
    option_group {group =&gt; 'global', category =&gt; 'Global Options'} =&gt; sub {
        option verbose =&gt; (
            type        =&gt; 'Count',
            short       =&gt; 'v',
            initialize  =&gt; 0,
            description =&gt; 'Increase verbosity',
        );
        option config =&gt; (
            type        =&gt; 'Scalar',
            short       =&gt; 'c',
            description =&gt; 'Path to config file',
        );
    };
</pre> <h3>Step 2: Define subcommand option packages</h3>
<p>Each subcommand is a separate package with its own options:</p>

<pre>    package My::CLI::Command::deploy;
    use strict;
    use warnings;
    use Getopt::Yath;
    option_group {group =&gt; 'deploy', category =&gt; 'Deploy Options'} =&gt; sub {
        option target =&gt; (
            type        =&gt; 'Scalar',
            short       =&gt; 't',
            description =&gt; 'Deployment target (staging, production)',
        );
        option dry_run =&gt; (
            type        =&gt; 'Bool',
            short       =&gt; 'n',
            default     =&gt; 0,
            description =&gt; 'Perform a dry run',
        );
    };
    sub run {
        my ($class, $settings) = @_;
        printf &quot;Deploying to %s (dry_run=%s, verbose=%d)\n&quot;,
            $settings-&gt;deploy-&gt;target // 'default',
            $settings-&gt;deploy-&gt;dry_run ? 'yes' : 'no',
            $settings-&gt;global-&gt;verbose;
    }
    package My::CLI::Command::test;
    use strict;
    use warnings;
    use Getopt::Yath;
    option_group {group =&gt; 'test', category =&gt; 'Test Options'} =&gt; sub {
        option jobs =&gt; (
            type        =&gt; 'Scalar',
            short       =&gt; 'j',
            default     =&gt; 1,
            description =&gt; 'Number of parallel test jobs',
        );
        option tags =&gt; (
            type        =&gt; 'List',
            split_on    =&gt; ',',
            description =&gt; 'Filter tests by tag',
        );
    };
    sub run {
        my ($class, $settings) = @_;
        printf &quot;Running tests with %d jobs (verbose=%d)\n&quot;,
            $settings-&gt;test-&gt;jobs,
            $settings-&gt;global-&gt;verbose;
    }
</pre> <h3>Step 3: Two-stage dispatch</h3>
<p>Parse global options first, stopping at the subcommand name. Then load the subcommand module, include its options, and parse the remaining arguments using the combined option set. Pass the settings object through so both stages share state.</p>

<pre>    package main;
    my %commands = (
        deploy =&gt; 'My::CLI::Command::deploy',
        test   =&gt; 'My::CLI::Command::test',
    );
    # Stage 1: Parse global options, stop at the subcommand name
    my $stage1 = My::CLI::parse_options(
        \@ARGV,
        stop_at_non_opts =&gt; 1,
    );
    my $command_name = $stage1-&gt;stop
        or die &quot;Usage: my-cli [global options] &lt;command&gt; [command options]\n&quot;;
    my $command_class = $commands{$command_name}
        or die &quot;Unknown command: $command_name\n&quot;;
    # Stage 2: Include command options, parse remaining args
    #          Carry forward settings so global values are preserved
    My::CLI::include_options($command_class);
    my $stage2 = My::CLI::parse_options(
        $stage1-&gt;remains,
        settings =&gt; $stage1-&gt;settings,
    );
    # Dispatch — settings object has both global and command groups
    $command_class-&gt;run($stage2-&gt;settings);
</pre> <h3>Example invocations</h3>
<pre>    $ my-cli -vv deploy --target production --dry-run
    Deploying to production (dry_run=yes, verbose=2)
    $ my-cli --config app.yml test -j8 --tags smoke,unit
    Running tests with 8 jobs (verbose=0)
</pre>
<p>The key techniques are:</p>
<ul> <li><b>stop_at_non_opts</b> in Stage 1 stops parsing at the subcommand name, placing it in &quot;$state-&gt;stop&quot; and the rest in &quot;$state-&gt;remains&quot;.</li> <li><b>include_options</b> merges the subcommand's options into the script's option instance before Stage 2.</li> <li><b>settings</b> is passed from Stage 1 to Stage 2 so the global values are preserved and both stages write into the same settings object.</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>Getopt::Yath - Main module documentation and API reference</dt> 
 
<dt>Getopt::Yath::State - The parse result object returned by parse_options</dt> 
 
<dt>Getopt::Yath::Option - Base option class and all available attributes</dt> 
 
<dt>Getopt::Yath::Settings - The parsed settings object</dt> 
 
<dt>Getopt::Yath::Instance - Internal option instance (advanced usage)</dt> 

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
