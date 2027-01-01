---
title: "AppConfig::State(3)"
name: "appconfig-state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-appconfig-state/"
description: "AppConfig::State – application configuration state"
---

<p>AppConfig::State – application configuration state</p> <h2>SYNOPSIS</h2>
<pre><code>    use AppConfig::State;
    my $state = AppConfig::State-&gt;new(\%cfg);
    $state-&gt;define("foo");            # very simple variable definition
    $state-&gt;define("bar", \%varcfg);  # variable specific configuration
    $state-&gt;define("foo|bar=i@");     # compact format
    $state-&gt;set("foo", 123);          # trivial set/get examples
    $state-&gt;get("foo");      
    $state-&gt;foo();                    # shortcut variable access 
    $state-&gt;foo(456);                 # shortcut variable update</code></pre><h2>OVERVIEW</h2>
<p>AppConfig::State is a Perl5 module to handle global configuration variables for perl programs. It maintains the state of any number of variables, handling default values, aliasing, validation, update callbacks and option arguments for use by other AppConfig::* modules.</p>
<p>AppConfig::State is distributed as part of the AppConfig bundle.</p> <h2>DESCRIPTION</h2> <h3>USING THE AppConfig::State MODULE</h3>
<p>To import and use the AppConfig::State module the following line should appear in your Perl script:</p>

<pre>     use AppConfig::State;
</pre>
<p>The AppConfig::State module is loaded automatically by the <b>new()</b> constructor of the AppConfig module.</p>
<p>AppConfig::State is implemented using object-oriented methods. A new AppConfig::State object is created and initialised using the <b>new()</b> method. This returns a reference to a new AppConfig::State object.</p>

<pre>    my $state = AppConfig::State-&gt;new();
</pre>
<p>This will create a reference to a new AppConfig::State with all configuration options set to their default values. You can initialise the object by passing a reference to a hash array containing configuration options:</p>

<pre>    $state = AppConfig::State-&gt;new( {
        CASE      =&gt; 1,
        ERROR     =&gt; \&amp;my_error,
    } );
</pre>
<p>The <b>new()</b> constructor of the AppConfig module automatically passes all parameters to the AppConfig::State <b>new()</b> constructor. Thus, any global configuration values and variable definitions for AppConfig::State are also applicable to AppConfig.</p>
<p>The following configuration options may be specified.</p>
<dl> 
<dt>CASE</dt> 
<dd>Determines if the variable names are treated case sensitively. Any non-zero value makes case significant when naming variables. By default, CASE is set to 0 and thus &quot;Variable&quot;, &quot;VARIABLE&quot; and &quot;VaRiAbLe&quot; are all treated as &quot;variable&quot;.</dd> 
<dt>CREATE</dt> 
<dd>By default, CREATE is turned off meaning that all variables accessed via <b>set()</b> (which includes access via shortcut such as &quot;$state-&gt;variable($value)&quot; which delegates to <b>set()</b>) must previously have been defined via <b>define()</b>. When CREATE is set to 1, calling set($variable, $value) on a variable that doesn't exist will cause it to be created automatically. <p>When CREATE is set to any other non-zero value, it is assumed to be a regular expression pattern. If the variable name matches the regex, the variable is created. This can be used to specify configuration file blocks in which variables should be created, for example:</p>  <pre>    $state = AppConfig::State-&gt;new( {
        CREATE =&gt; '^define_',
    } );
    </pre> <p>In a config file:</p>  <pre>    [define]
    name = fred           # define_name gets created automatically
    [other]
    name = john           # other_name doesn't - warning raised
    </pre> <p>Note that a regex pattern specified in CREATE is applied to the real variable name rather than any alias by which the variables may be accessed.</p> </dd> 
<dt>PEDANTIC</dt> 
<dd>The PEDANTIC option determines what action the configuration file (AppConfig::File) or argument parser (AppConfig::Args) should take on encountering a warning condition (typically caused when trying to set an undeclared variable). If PEDANTIC is set to any true value, the parsing methods will immediately return a value of 0 on encountering such a condition. If PEDANTIC is not set, the method will continue to parse the remainder of the current file(s) or arguments, returning 0 when complete. <p>If no warnings or errors are encountered, the method returns 1.</p> <p>In the case of a system error (e.g. unable to open a file), the method returns undef immediately, regardless of the PEDANTIC option.</p> </dd> 
<dt>ERROR</dt> 
<dd>Specifies a user-defined error handling routine. When the handler is called, a format string is passed as the first parameter, followed by any additional values, as per printf(3C).</dd> 
<dt>DEBUG</dt> 
<dd>Turns debugging on or off when set to 1 or 0 accordingly. Debugging may also be activated by calling <b>_debug()</b> as an object method (&quot;$state-&gt;_debug(1)&quot;) or as a package function (AppConfig::State::_debug(1)), passing in a true/false value to set the debugging state accordingly. The package variable $AppConfig::State::DEBUG can also be set directly. <p>The <b>_debug()</b> method returns the current debug value. If a new value is passed in, the internal value is updated, but the previous value is returned.</p> <p>Note that any AppConfig::File or App::Config::Args objects that are instantiated with a reference to an App::State will inherit the DEBUG (and also PEDANTIC) values of the state at that time. Subsequent changes to the AppConfig::State debug value will not affect them.</p> </dd> 
<dt>GLOBAL</dt> 
<dd>The GLOBAL option allows default values to be set for the DEFAULT, ARGCOUNT, EXPAND, VALIDATE and ACTION options for any subsequently defined variables.  <pre>    $state = AppConfig::State-&gt;new({
        GLOBAL =&gt; {
            DEFAULT  =&gt; '&lt;undef&gt;',     # default value for new vars
            ARGCOUNT =&gt; 1,             # vars expect an argument
            ACTION   =&gt; \&amp;my_set_var,  # callback when vars get set
        }
    });
    </pre> <p>Any attributes specified explicitly when a variable is defined will override any GLOBAL values.</p> <p>See &quot;DEFINING VARIABLES&quot; below which describes these options in detail.</p> </dd>
</dl> <h3>DEFINING VARIABLES</h3>
<p>The define() function is used to pre-declare a variable and specify its configuration.</p>

<pre>    $state-&gt;define(&quot;foo&quot;);
</pre>
<p>In the simple example above, a new variable called &quot;foo&quot; is defined. A reference to a hash array may also be passed to specify configuration information for the variable:</p>

<pre>    $state-&gt;define(&quot;foo&quot;, {
            DEFAULT   =&gt; 99,
            ALIAS     =&gt; 'metavar1',
        });
</pre>
<p>Any variable-wide GLOBAL values passed to the <b>new()</b> constructor in the configuration hash will also be applied. Values explicitly specified in a variable's <b>define()</b> configuration will override the respective GLOBAL values.</p>
<p>The following configuration options may be specified</p>
<dl> 
<dt>DEFAULT</dt> 
<dd>The DEFAULT value is used to initialise the variable.  <pre>    $state-&gt;define(&quot;drink&quot;, {
            DEFAULT =&gt; 'coffee',
        });
    print $state-&gt;drink();        # prints &quot;coffee&quot;
    </pre> </dd> 
<dt>ALIAS</dt> 
<dd>The ALIAS option allows a number of alternative names to be specified for this variable. A single alias should be specified as a string. Multiple aliases can be specified as a reference to an array of alternatives or as a string of names separated by vertical bars, '|'. e.g.:  <pre>    # either
    $state-&gt;define(&quot;name&quot;, {
            ALIAS  =&gt; 'person',
        });
    # or
    $state-&gt;define(&quot;name&quot;, {
            ALIAS =&gt; [ 'person', 'user', 'uid' ],
        });
    # or
    $state-&gt;define(&quot;name&quot;, {
            ALIAS =&gt; 'person|user|uid',
        });
    $state-&gt;user('abw');     # equivalent to $state-&gt;name('abw');
    </pre> </dd> 
<dt>ARGCOUNT</dt> 
<dd>The ARGCOUNT option specifies the number of arguments that should be supplied for this variable. By default, no additional arguments are expected for variables (ARGCOUNT_NONE). <p>The ARGCOUNT_* constants can be imported from the AppConfig module:</p>  <pre>    use AppConfig ':argcount';
    $state-&gt;define('foo', { ARGCOUNT =&gt; ARGCOUNT_ONE });
    </pre> <p>or can be accessed directly from the AppConfig package:</p>  <pre>    use AppConfig;
    $state-&gt;define('foo', { ARGCOUNT =&gt; AppConfig::ARGCOUNT_ONE });
    </pre> <p>The following values for ARGCOUNT may be specified.</p> </dd>
</dl> <dl> 
<dt>ARGCOUNT_NONE (0)</dt> 
<dd>Indicates that no additional arguments are expected. If the variable is identified in a confirguration file or in the command line arguments, it is set to a value of 1 regardless of whatever arguments follow it.</dd> 
<dt>ARGCOUNT_ONE (1)</dt> 
<dd>Indicates that the variable expects a single argument to be provided. The variable value will be overwritten with a new value each time it is encountered.</dd> 
<dt>ARGCOUNT_LIST (2)</dt> 
<dd>Indicates that the variable expects multiple arguments. The variable value will be appended to the list of previous values each time it is encountered.</dd> 
<dt>ARGCOUNT_HASH (3)</dt> 
<dd>Indicates that the variable expects multiple arguments and that each argument is of the form &quot;key=value&quot;. The argument will be split into a key/value pair and inserted into the hash of values each time it is encountered.</dd>
</dl> 
<dl> 
<dt>ARGS</dt> 
<dd>The ARGS option can also be used to specify advanced command line options for use with AppConfig::Getopt, which itself delegates to Getopt::Long. See those two modules for more information on the format and meaning of these options.  <pre>    $state-&gt;define(&quot;name&quot;, {
            ARGS =&gt; &quot;=i@&quot;,
        });
    </pre> </dd> 
<dt>EXPAND</dt> 
<dd>The EXPAND option specifies how the AppConfig::File processor should expand embedded variables in the configuration file values it reads. By default, EXPAND is turned off (EXPAND_NONE) and no expansion is made. <p>The EXPAND_* constants can be imported from the AppConfig module:</p>  <pre>    use AppConfig ':expand';
    $state-&gt;define('foo', { EXPAND =&gt; EXPAND_VAR });
    </pre> <p>or can be accessed directly from the AppConfig package:</p>  <pre>    use AppConfig;
    $state-&gt;define('foo', { EXPAND =&gt; AppConfig::EXPAND_VAR });
    </pre> <p>The following values for EXPAND may be specified. Multiple values should be combined with vertical bars , '|', e.g. &quot;EXPAND_UID | EXPAND_VAR&quot;).</p> </dd>
</dl> <dl> 
<dt>EXPAND_NONE</dt> 
<dd>Indicates that no variable expansion should be attempted.</dd> 
<dt>EXPAND_VAR</dt> 
<dd>Indicates that variables embedded as $var or $(var) should be expanded to the values of the relevant AppConfig::State variables.</dd> 
<dt>EXPAND_UID</dt> 
<dd>Indicates that '~' or '~uid' patterns in the string should be expanded to the current users ($&lt;), or specified user's home directory. In the first case, &quot;~&quot; is expanded to the value of the &quot;HOME&quot; environment variable. In the second case, the getpwnam() method is used if it is available on your system (which it isn't on Win32).</dd> 
<dt>EXPAND_ENV</dt> 
<dd>Inidicates that variables embedded as ${var} should be expanded to the value of the relevant environment variable.</dd> 
<dt>EXPAND_ALL</dt> 
<dd>Equivalent to &quot;EXPAND_VARS | EXPAND_UIDS | EXPAND_ENVS&quot;).</dd> 
<dt>EXPAND_WARN</dt> 
<dd>Indicates that embedded variables that are not defined should raise a warning. If PEDANTIC is set, this will cause the <b>read()</b> method to return 0 immediately.</dd>
</dl> 
<dl> 
<dt>VALIDATE</dt> 
<dd>Each variable may have a sub-routine or regular expression defined which is used to validate the intended value for a variable before it is set. <p>If VALIDATE is defined as a regular expression, it is applied to the value and deemed valid if the pattern matches. In this case, the variable is then set to the new value. A warning message is generated if the pattern match fails.</p> <p>VALIDATE may also be defined as a reference to a sub-routine which takes as its arguments the name of the variable and its intended value. The sub-routine should return 1 or 0 to indicate that the value is valid or invalid, respectively. An invalid value will cause a warning error message to be generated.</p> <p>If the GLOBAL VALIDATE variable is set (see GLOBAL in DESCRIPTION above) then this value will be used as the default VALIDATE for each variable unless otherwise specified.</p>  <pre>    $state-&gt;define(&quot;age&quot;, {
            VALIDATE =&gt; '\d+',
        });
    $state-&gt;define(&quot;pin&quot;, {
            VALIDATE =&gt; \&amp;check_pin,
        });
    </pre> </dd> 
<dt>ACTION</dt> 
<dd>The ACTION option allows a sub-routine to be bound to a variable as a callback that is executed whenever the variable is set. The ACTION is passed a reference to the AppConfig::State object, the name of the variable and the value of the variable. <p>The ACTION routine may be used, for example, to post-process variable data, update the value of some other dependant variable, generate a warning message, etc.</p> <p>Example:</p>  <pre>    $state-&gt;define(&quot;foo&quot;, { ACTION =&gt; \&amp;my_notify });
    sub my_notify {
        my $state = shift;
        my $var   = shift;
        my $val   = shift;
        print &quot;$variable set to $value&quot;;
    }
    $state-&gt;foo(42);        # prints &quot;foo set to 42&quot;
    </pre> <p>Be aware that calling &quot;$state-&gt;set()&quot; to update the same variable from within the ACTION function will cause a recursive loop as the ACTION function is repeatedly called.</p> </dd>
</dl> <h3>DEFINING VARIABLES USING THE COMPACT FORMAT</h3>
<p>Variables may be defined in a compact format which allows any ALIAS and ARGS values to be specified as part of the variable name. This is designed to mimic the behaviour of Johan Vromans' Getopt::Long module.</p>
<p>Aliases for a variable should be specified after the variable name, separated by vertical bars, '|'. Any ARGS parameter should be appended after the variable name(s) and/or aliases.</p>
<p>The following examples are equivalent:</p>

<pre>    $state-&gt;define(&quot;foo&quot;, { 
            ALIAS =&gt; [ 'bar', 'baz' ],
            ARGS  =&gt; '=i',
        });
    $state-&gt;define(&quot;foo|bar|baz=i&quot;);
</pre> <h3>READING AND MODIFYING VARIABLE VALUES</h3>
<p>AppConfig::State defines two methods to manipulate variable values:</p>

<pre>    set($variable, $value);
    get($variable);
</pre>
<p>Both functions take the variable name as the first parameter and set() takes an additional parameter which is the new value for the variable. set() returns 1 or 0 to indicate successful or unsuccessful update of the variable value. If there is an ACTION routine associated with the named variable, the value returned will be passed back from set(). The get() function returns the current value of the variable.</p>
<p>Once defined, variables may be accessed directly as object methods where the method name is the same as the variable name. i.e.</p>

<pre>    $state-&gt;set(&quot;verbose&quot;, 1);
</pre>
<p>is equivalent to</p>

<pre>    $state-&gt;verbose(1);
</pre>
<p>Without parameters, the current value of the variable is returned. If a parameter is specified, the variable is set to that value and the result of the <b>set()</b> operation is returned.</p>

<pre>    $state-&gt;age(29);        # sets 'age' to 29, returns 1 (ok)
</pre> <h3>VARLIST</h3>
<p>The <b>varlist()</b> method can be used to extract a number of variables into a hash array. The first parameter should be a regular expression used for matching against the variable names.</p>

<pre>    my %vars = $state-&gt;varlist(&quot;^file&quot;);   # all &quot;file*&quot; variables
</pre>
<p>A second parameter may be specified (any true value) to indicate that the part of the variable name matching the regex should be removed when copied to the target hash.</p>

<pre>    $state-&gt;file_name(&quot;/tmp/file&quot;);
    $state-&gt;file_path(&quot;/foo:/bar:/baz&quot;);
    my %vars = $state-&gt;varlist(&quot;^file_&quot;, 1);
    # %vars:
    #    name =&gt; /tmp/file
    #    path =&gt; &quot;/foo:/bar:/baz&quot;
</pre> <h3>INTERNAL METHODS</h3>
<p>The interal (private) methods of the AppConfig::State class are listed below.</p>
<p>They aren't intended for regular use and potential users should consider the fact that nothing about the internal implementation is guaranteed to remain the same. Having said that, the AppConfig::State class is intended to co-exist and work with a number of other modules and these are considered &quot;friend&quot; classes. These methods are provided, in part, as services to them. With this acknowledged co-operation in mind, it is safe to assume some stability in this core interface.</p>
<p>The <b>_varname()</b> method can be used to determine the real name of a variable from an alias:</p>

<pre>    $varname-&gt;_varname($alias);
</pre>
<p>Note that all methods that take a variable name, including those listed below, can accept an alias and automatically resolve it to the correct variable name. There is no need to call <b>_varname()</b> explicitly to do alias expansion. The <b>_varname()</b> method will fold all variables names to lower case unless CASE sensititvity is set.</p>
<p>The <b>_exists()</b> method can be used to check if a variable has been defined:</p>

<pre>    $state-&gt;_exists($varname);
</pre>
<p>The <b>_default()</b> method can be used to reset a variable to its default value:</p>

<pre>    $state-&gt;_default($varname);
</pre>
<p>The <b>_expand()</b> method can be used to determine the EXPAND value for a variable:</p>

<pre>    print &quot;$varname EXPAND: &quot;, $state-&gt;_expand($varname), &quot;\n&quot;;
</pre>
<p>The <b>_argcount()</b> method returns the value of the ARGCOUNT attribute for a variable:</p>

<pre>    print &quot;$varname ARGCOUNT: &quot;, $state-&gt;_argcount($varname), &quot;\n&quot;;
</pre>
<p>The <b>_validate()</b> method can be used to determine if a new value for a variable meets any validation criteria specified for it. The variable name and intended value should be passed in. The methods returns a true/false value depending on whether or not the validation succeeded:</p>

<pre>    print &quot;OK\n&quot; if $state-&gt;_validate($varname, $value);
</pre>
<p>The <b>_pedantic()</b> method can be called to determine the current value of the PEDANTIC option.</p>

<pre>    print &quot;pedantic mode is &quot;, $state-&gt;_pedantic() ? &quot;on&quot; ; &quot;off&quot;, &quot;\n&quot;;
</pre>
<p>The <b>_debug()</b> method can be used to turn debugging on or off (pass 1 or 0 as a parameter). It can also be used to check the debug state, returning the current internal value of $AppConfig::State::DEBUG. If a new debug value is provided, the debug state is updated and the previous state is returned.</p>

<pre>    $state-&gt;_debug(1);               # debug on, returns previous value
</pre>
<p>The _dump_var($varname) and <b>_dump()</b> methods may also be called for debugging purposes.</p>

<pre>    $state-&gt;_dump_var($varname);    # show variable state
    $state-&gt;_dump();                # show internal state and all vars
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley, &lt;abw@wardley.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2007 Andy Wardley. All Rights Reserved.</p>
<p>Copyright (C) 1997,1998 Canon Research Centre Europe Ltd.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>AppConfig, AppConfig::File, AppConfig::Args, AppConfig::Getopt</p>
