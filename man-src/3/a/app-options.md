---
title: "App::Options(3)"
name: "app-options"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-options/"
description: "App::Options – Combine command line options, environment vars, and option file values (for program configuration)"
---

<p>App::Options – Combine command line options, environment vars, and option file values (for program configuration)</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl -w
    use strict;
    use App::Options;   # reads option values into %App::options by default
    # do something with the options (in %App::options)
    use DBI;
    $dsn = "dbi:mysql:database=$App::options{dbname}";
    $dbh = DBI-&gt;connect($dsn, $App::options{dbuser}, $App::options{dbpass});
    ...
  Get help from the command line (assuming program is named "prog") ...
    prog -?
    prog --help
  Option values may be provided on the command line, in environment
  variables, and option files.  (i.e. $ENV{APP_DBNAME} would set
  the value of %App::options{dbname} by default.)
  The "dbname" and other options could also be set in one of the
  following configuration files
    /etc/app/policy.conf
    $HOME/.app/prog.conf
    $HOME/.app/app.conf
    $PROGDIR/prog.conf
    $PROGDIR/app.conf
    $PREFIX/etc/app/prog.conf
    $PREFIX/etc/app/app.conf
    /etc/app/app.conf
  with a file format like
    [prog]
    dbname = prod
    dbuser = scott
    dbpass = tiger
  See below for a more detailed explanation of these and other
  advanced features.</code></pre><h2>DESCRIPTION</h2>
<p>App::Options combines command-line arguments, environment variables, option files, and program defaults to produce a hash of option values.</p> <h2>RELATION TO OTHER CONFIGURATION/OPTION PARSING MODULES</h2>
<p>A number of modules are posted on CPAN which do command-line processing.</p>

<pre> http://search.cpan.org/modlist/Option_Parameter_Config_Processing
</pre>
<p>App::Options is different than most of the Getopt::* modules because it integrates the processing of command line options, environment variables, and config files.</p>
<p>Furthermore, its special treatment of the &quot;perlinc&quot; option facilitates the inclusion (&quot;use&quot;) of application-specific perl modules from special places to enable the installation of multiple versions of an application on the same system (i.e. /usr/myproduct/version).</p>
<p>The description of the AppConfig distribution sounds similar to what is described here. However, the following are some key differences.</p>

<pre> * App::Options does its option processing in the BEGIN block.
   This allows for the @INC variable to be modified in time
   for subsequent &quot;use&quot; and &quot;require&quot; statements.
 * App::Options &quot;sections&quot; (i.e. &quot;[cleanup]&quot;) are conditional.
   It is conditional in App::Options, allowing you to use one
   set of option files to configure an entire suite of programs
   and scripts.  In AppConfig, the section name is simply a 
   prefix which gets prepended to subsequest option names.
 * App::Options consults a cascading set of option files.
   These files include those which are system global, project
   global, and user private.  This allows for system
   administrators, project developers, and individual
   users to all have complementary roles in defining
   the configuration values.
 * App::Options is not a toolkit but a standardized way of
   doing option processing.  With AppConfig, you still have
   to decide where to put config files, and you still have to
   code the &quot;--help&quot; feature.  With App::Options, you simply
   &quot;use App::Options;&quot; and all the hard work is done.
   Advanced options can be added later as necessary as args
   to the &quot;use App::Options;&quot; statement.
</pre>
<p>App::Options is also the easiest command-line processing system that I have found anywhere. It then provides a smooth transition to more advanced features only as they are needed. Every single quick and dirty script I ever write from now on can afford to use App::Options.</p>
<p>The documentation of App::Options takes three forms below.</p>

<pre>  API Reference - describing the API (methods, args)
  Logic Flow - describing the order and logic of processing
  Usage Tutorial - describing how to use the API in practical situations
</pre> <h2>RELATION TO THE P5EE PROJECT</h2>
<p>App::Options was motivated by and supports the P5EE/App-Context variant of the Perl 5 Enterprise Environment (P5EE). However, App::Options has no dependency on any other module in the P5EE project, and it is very useful without any knowledge or use of other elements of the P5EE project.</p>
<p>See the P5EE web sites for more information on the P5EE project.</p>

<pre>    http://www.officevision.com/pub/p5ee/index.html
</pre> <h2>API REFERENCE: Methods</h2> <h3><b>init()</b></h3>
<pre>    * Signature: App::Options-&gt;init();
    * Signature: App::Options-&gt;init(%named);
    * Signature: App::Options-&gt;init($myvalues);
    * Signature: App::Options-&gt;init($myvalues, %named);
     (NOTE: %named represents a list of name/value pairs used as named args.
            Params listed below without a $ are named args.)
    * Param:  $myvalues     HASH
              specify a hash reference other than %App::options to put
              configuration values in.
    * Param:  values        HASH
              specify a hash reference other than %App::options to put
              configuration values in.
    * Param:  options       ARRAY
              specify a limited, ordered list of options to be displayed
              when the &quot;--help&quot; or &quot;-?&quot; options are invoked
    * Param:  option        HASH
              specify additional attributes of any of
              the various options to the program (see below)
    * Param:  no_cmd_args 
              do not process command line arguments
    * Param:  no_env_vars 
              do not read environment variables
    * Param:  no_option_file 
              do not read in the option file(s)
    * Param:  print_usage 
              provide an alternate print_usage() function
    * Return: void
    * Throws: &quot;App::Options-&gt;init(): must have an even number of vars/values for named args&quot;
    * Throws: &quot;App::Options-&gt;init(): 'values' arg must be a hash reference&quot;
    * Throws: &quot;App::Options-&gt;init(): 'option' arg must be a hash reference&quot;
    * Throws: &quot;App::Options-&gt;init(): 'options' arg must be an array reference&quot;
    * Since:  0.60
    Sample Usage: (normal)
    use App::Options;       # invokes init() automatically via import()
    This is functionally equivalent to the following, but that's not
    near as nice to write at the top of your programs.
    BEGIN {
        use App::Options qw(:none); # import() does not call init()
        App::Options-&gt;init();       # we call init() manually
    }
    Or we could have used a more full-featured version ...
    use App::Options (
        values =&gt; \%MyPackage::options,
        options =&gt; [ &quot;option_file&quot;, &quot;prefix&quot;, &quot;app&quot;,
                     &quot;perlinc&quot;, &quot;debug_options&quot;, &quot;import&quot;, ],
        option =&gt; {
            option_file   =&gt; { default =&gt; &quot;~/.app/app.conf&quot; },         # set default
            app           =&gt; { default =&gt; &quot;app&quot;, type =&gt; &quot;string&quot; }, # default &amp; type
            prefix        =&gt; { type =&gt; &quot;string&quot;, required =&gt; 1; env =&gt; &quot;PREFIX&quot; },
            perlinc       =&gt; undef,         # no default
            debug_options =&gt; { type =&gt; &quot;int&quot; },
            import        =&gt; { type =&gt; &quot;string&quot; },
            flush_imports =&gt; 1,
        },
        no_cmd_args =&gt; 1,
        no_env_vars =&gt; 1,
        no_option_file =&gt; 1,
        print_usage =&gt; sub { my ($values, $init_args) = @_; print &quot;Use it right!\n&quot;; },
    );
</pre>
<p>The <b>init()</b> method is usually called during the <b>import()</b> operation when the normal usage (&quot;use App::Options;&quot;) is invoked.</p>
<p>The <b>init()</b> method reads the command line args (@ARGV), then finds an options file, and loads it, all in a way which can be done in a BEGIN block (minimal dependencies). This is important to be able to modify the @INC array so that normal &quot;use&quot; and &quot;require&quot; statements will work with the configured @INC path.</p>
<p>The following named arguments are understood by the <b>init()</b> method.</p>

<pre>    values - specify a hash reference other than %App::options to
             put option values in.
    options - specify a limited, ordered list of options to be
              displayed when the &quot;--help&quot; or &quot;-?&quot; options are invoked
    option - specify optional additional information about any of
             the various options to the program (see below)
    no_cmd_args - do not process command line arguments
    no_env_vars - do not read environment variables
    no_option_file - do not read in the option file
    show_all - force showing all options in &quot;--help&quot; even when
             &quot;options&quot; list specified
    print_usage - provide an alternate print_usage() function
    args_description - provide descriptive text for what the args
             of the program are (command line args after the options).
             This is printed in the usage page (--help or -?).
             By default, it is simply &quot;[args]&quot;.
</pre>
<p>The additional information that can be specified about any individual option variable using the &quot;option&quot; arg above is as follows.</p>

<pre>    default - the default value if none supplied on the command
        line, in an environment variable, or in an option file
    required - the program will not run unless a value is provided
        for this option
    type - if a value is provided, the program will not run unless
        the value matches the type (&quot;string&quot;, &quot;integer&quot;, &quot;float&quot;,
        &quot;boolean&quot;, &quot;date&quot;, &quot;time&quot;, &quot;datetime&quot;, &quot;/regexp/&quot;).
    env - a list of semicolon-separated environment variable names
        to be used to find the value instead of &quot;APP_{VARNAME}&quot;.
    description - printed next to the option in the &quot;usage&quot; page
    secure - identifies an option as being &quot;secure&quot; (i.e. a password)
        and that it should never be printed in plain text in a help
        message (-?).  All options which end in &quot;pass&quot;, &quot;passwd&quot;, or
        &quot;password&quot; are also assumed to be secure unless a secure =&gt; 0
        setting exists. If the value of the &quot;secure&quot; attribute is greater
        than 1, a heightened security level is enforced: 2=ensure that
        the value can never be supplied on a command line or from the
        environment but only from a file that only the user running the
        program has read/write access to.  This value will also never be
        read from the environment or the command line because these are
        visible to other users.  If the security_policy_level variable
        is set, any true value for the &quot;secure&quot; attribute will result in
        the value being set to the &quot;security_policy_level&quot; value.
    value_description - printed within angle brackets (&quot;&lt;&gt;&quot;) in the
        &quot;usage&quot; page as the description of the option value
        (i.e. --option_name=&lt;value_description&gt;)
</pre>
<p>The <b>init()</b> method stores command line options and option file values all in the global %App::options hash (unless the &quot;values&quot; argument specifies another reference to a hash to use).</p>
<p>The special options are as follows.</p>

<pre>    option_file - specifies the exact file name of the option file to be
       used (i.e. &quot;app --option_file=/path/to/app.conf&quot;).
    app - specifies the tag that will be used when searching for
       an option file. (i.e. &quot;app --app=myapp&quot; will search for &quot;myapp.conf&quot;
       before it searches for &quot;app.conf&quot;)
       &quot;app&quot; is automatically set with the stem of the program file that 
       was run (or the first part of PATH_INFO) if it is not supplied at
       the outset as an argument.
    prefix - This represents the base directory of the software
       installation (i.e. &quot;/usr/myproduct/1.3.12&quot;).  If it is not
       set explicitly, it is detected from the following places:
          1. PREFIX environment variable
          2. the real path of the program with /bin or /cgi-bin stripped
          3. /usr/local (or whatever &quot;prefix&quot; perl was compiled with)
       If it is autodetected from one of those three places, that is
       only provisional, in order to find the &quot;option_file&quot;.  The &quot;prefix&quot;
       variable should be set authoritatively in the &quot;option_file&quot; if it
       is desired to be in the $values structure.
    perlinc - a path of directories to prepend to the @INC search path.
       This list of directories is separated by any combination of
       [,; ] characters.
    debug_options - if this is set, a variety of debug information is
       printed out during the option processing.  This helps in debugging
       which option files are being used and what the resulting variable
       values are.  The following numeric values are defined.
          1 = print the basic steps of option processing
          2 = print each option file searched, final values, and resulting @INC
          3 = print each value as it is set in the option hash
          4 = print overrides from ENV and variable substitutions
          5 = print each line of each file with exclude_section indicator
          6 = print option file section tags, condition evaluation, and
              each value found (even if it is not set in the final values)
          7 = print final values
    import - a list of additional option files to be processed.
       An imported file goes on the head of the queue of files to be
       processed.
    hostname - the hostname as returned by the hostname() function
       provided by Sys::Hostname (may or may not include domain
       qualifiers as a fully qualified domain name).
    host - same as hostname, but with any trailing domain name removed.
       (everything after the first &quot;.&quot;)
    flush_imports - flush all pending imported option files.
    security_policy_level - When set, this enforces that whenever secure
       attributes are applied, they are set to the same level. When set
       0, all of the security features are disabled (passwords can be
       viewed with &quot;--security_policy_level=0 --help&quot;).  When set to 2,
       all secure options can only be read from files which do not have
       read/write permission by any other user except the one running the
       program.
</pre> <h2>LOGIC FLOW: OPTION PROCESSING DETAILS</h2>
<p>Basic Concept - By calling App::Options-&gt;<b>init()</b>, your program parses the command line, environment variables, and option files, and puts var/value pairs into a global option hash, %App::options. Just include the following at the top of your program in order to imbue it with many valuable option-setting capabilities.</p>

<pre>    use App::Options;
</pre>
<p>When you &quot;use&quot; the App::Options module, the <b>import()</b> method is called automatically. This calls the <b>init()</b> method, passing along all of its parameters.</p>
<p>One of the args to <b>init()</b> is the &quot;values&quot; arg, which allows for a different hash to be specified as the target of all option variables and values.</p>

<pre>    use App::Options (values =&gt; \%Mymodule::opts);
</pre>
<p>Throughout the following description of option processing, the %App::options hash may be referred to as the &quot;options hash&quot;. However it will be understood that some other hash (as specified by the &quot;values&quot; arg) may actually be used.</p> <h3>Command Line Arguments</h3>
<p>Unless the &quot;no_cmd_args&quot; arg is specified to <b>init()</b>, the first source of option values is the command line.</p>
<p>Each command line argument that begins with a &quot;-&quot; or a &quot;--&quot; is considered to be an option. It may take any form such as</p>

<pre>    --verbose      # long option, no arg
    --verbose=5    # long option, with arg
    --city=ATL     # long option, with arg
    -x             # short option, no arg
    -t=12:30       # short option, with arg
</pre>
<p>All detected options are shifted out of @ARGV and the values are set in the options hash (%App::options). Options without args are understood to have a value of &quot;1&quot;. So &quot;--verbose&quot; is identical to &quot;--verbose=1&quot;.</p>
<p>Naturally, the &quot;--&quot; option terminates command line option processing.</p> <h3>Command Line Argument Variable Substitution</h3>
<p>Any value which includes a variable undergoes variable substitution before it is placed in the option hash. i.e.</p>

<pre>    logdir = ${prefix}/log
</pre>
<p>This line will be expanded properly. (Of course, the variable and its value should be already set in the option hash.)</p>
<p>Variable substitution is also performed to interpolate values from the environment.</p>

<pre>    port = $ENV{HTTP_PORT}
</pre> <h3>Special Option &quot;app&quot;</h3>
<p>If the special option, &quot;app&quot;, was not given on the command line, it is initialized. This option is useful for including or excluding different sections of the option files.</p>
<p>To handle the special case that the program is running in a CGI environment, the PATH_INFO variable is checked first. The first segment of the PATH_INFO is stripped off, and that becomes the value of the &quot;app&quot; option.</p>
<p>Otherwise, the stem of the program name becomes the value of the &quot;app&quot; option. The stem is the program name without any trailing extension (i.e. &quot;.exe&quot;, &quot;.pl&quot;, etc.).</p> <h3>The Program Directory</h3>
<p>One of the places that will be searched for option files is the directory in which the program exists on the file system. This directory is known internally as &quot;$prog_dir&quot;.</p> <h3>Special Option &quot;prefix&quot;</h3>
<p>The special option, &quot;prefix&quot;, represents the root directory of the software installation. On a Unix system, a suite of software might by installed at &quot;/usr/myproduct/thisversion&quot;, and that would be the &quot;prefix&quot;. Under this directory, you would expect to find the &quot;src&quot;, &quot;bin&quot;, &quot;lib&quot;, and &quot;etc&quot; directories, as well as perhaps &quot;cgi-bin&quot;, &quot;htdocs&quot;, and others.</p>
<p>If the &quot;prefix&quot; option is not specified on the command line, the $PREFIX environment variable is used.</p>
<p>If that is not set, the $prog_dir with the trailing &quot;/bin&quot; or &quot;/cgi-bin&quot; stripped off is used.</p> <h3>Option Files</h3>
<p>Unless the &quot;no_option_file&quot; arg is specified to <b>init()</b>, the next source of option values is the option files.</p>
<p>By default, a cascading set of option files are all consulted to allow individual users to specify values that override the normal values for certain programs. Furthermore, the values for individual programs can override the values configured generally system-wide.</p>
<p>The resulting value for an option variable comes from the first place that it is ever seen. Subsequent mentions of the option variable within the same or other option files will be ignored.</p>
<p>The following files are consulted in order.</p>

<pre>    $ENV{HOME}/.app/$app.conf
    $ENV{HOME}/.app/app.conf
    $prog_dir/$app.conf
    $prog_dir/app.conf
    $prefix/etc/app/$app.conf
    $prefix/etc/app/app.conf
    /etc/app/app.conf
</pre>
<p>Thus, a system administrator might set up the $prefix/etc/app/app.conf file with system-wide defaults. All option configuration could be done in this single file, separating the relevant variables into different sections for each different program to be configured.</p>
<p>However, if the administrator decided that there were too many parameters for a single program such that it cluttered this file, he might put the option values for that program into the $prefix/etc/app/$app.conf file. This distinction is a matter of preference, as both methods are equally functional.</p>
<p>A program developer may decide to override some of the system-wide option values for everyone by putting option files in the program's own directory.</p>
<p>Furthermore, a user may decide to override some of the resulting option values by putting some option files in the appropriate place under his home directory.</p>
<p>This separation of config files also allows for secure information (such as database passwords) to be required to be provided in the user's own (secured) option files rather than in read-only system-wide option files.</p>
<p>Specifying the &quot;--debug_options&quot; option on the command line will assist in figuring out which files App::Options is looking at.</p> <h3>Option File Format</h3>
<p>In general an option file takes the form of lines with &quot;var = value&quot;.</p>

<pre>   dbname   = prod     # this is the production database
   dbuser   = scott
   dbpass   = tiger
</pre>
<p>Trailing comments (preceded by a &quot;#&quot;) are trimmed off. Spaces before and after the variable, and before and after the value are all trimmed off. Then enclosing double-quotes (&quot;) are trimmed off. Variables can be any of the characters in [a-zA-Z0-9_.-]. Values can be any printable characters or the empty string. Any lines which aren't recognizable as &quot;var = value&quot; lines or section headers (see below) are ignored.</p>
<p>If certain variables should be set only for certain programs (or under certain other conditions), section headers may be introduced. The special section headers &quot;[ALL]&quot; and &quot;[]&quot; specify the end of a conditional section and the resumption of unconditional option variables.</p>

<pre>   [progtest]
   dbname   = test     # this is the test database
   [ALL]
   dbname   = prod     # this is the production database
   dbuser   = scott
   dbpass   = tiger
</pre>
<p>In this case, the &quot;progtest&quot; program will get &quot;dbname = test&quot; while all other programs will get &quot;dbname = prod&quot;.</p>
<p>Note that you would not get the desired results if the &quot;dbname = prod&quot; statement was above the &quot;[progtest]&quot; header. Once an option variable is set, no other occurrence of that variable in any option file will override it.</p>
<p>For the special case where you want to specify a section for only one variable as above, the following shortcut is provided.</p>

<pre>   [progtest] dbname = test # this is the test database
   dbname   = prod          # this is the production database
   dbuser   = scott
   dbpass   = tiger
</pre>
<p>The &quot;[progtest]&quot; section header applied for only the single line.</p>
<p>Furthermore, if it were desired to make this override for all programs containing &quot;test&quot; in them, you would use the following syntax.</p>

<pre>   [/test/] dbname = test   # this is the test database
   dbname   = prod          # this is the production database
   dbuser   = scott
   dbpass   = tiger
</pre>
<p>The &quot;[/test/]&quot; section header tested the &quot;app&quot; option using an arbitrary regular expression.</p>
<p>The section headers can create a condition for inclusion based on any of the variables currently in the option hash. In fact, &quot;[progtest]&quot; is just a synonym for &quot;[app=progtest]&quot; and &quot;[/test/]&quot; is a synonym for &quot;[app=/test/]&quot;.</p>
<p>If, for instance, the usernames and passwords were different for the different databases, you might have the following.</p>

<pre>   [/test/] dbname = test   # progs with &quot;test&quot; go to test database
   dbname   = prod          # other progs go to the production database
   [dbname=test]            # progs
   dbuser   = scott
   dbpass   = tiger
   [dbname=prod]
   dbuser   = mike
   dbpass   = leopard
</pre>
<p>The conditions created by a section header may be the result of more than a single condition.</p>

<pre>   [dbname=test;dbuser=scott]
   dbpass = tiger
   [dbname=test;dbuser=ken]
   dbpass = ocelot
   [dbname=prod;dbuser=scott]
   dbpass = tiger62
   [dbname=prod;dbuser=ken]
   dbpass = 3.ocelot_
</pre>
<p>Any number of conditions can be included with semicolons separating them.</p>
<p>Each time a variable/value pair is found in an option file, it is only included in the option hash if that variable is currently not defined in the option hash. Therefore, option files never override command line parameters.</p> <h3>Option Environment Variables and Variable Substitution</h3>
<p>For each variable/value pair that is to be inserted into the option hash from the option files, the corresponding environment variables are searched to see if they are defined. The environment always overrides an option file value. (If the &quot;no_env_vars&quot; arg was given to the <b>init()</b> method, this whole step of checking the environment is skipped.)</p>
<p>By default, the environment variable for an option variable named &quot;dbuser&quot; would be &quot;APP_DBUSER&quot;. However, if the &quot;env&quot; attribute of the &quot;dbuser&quot; option is set, a different environment variable may be checked instead (see the Tutorial below for examples).</p>
<p>After checking the environment for override values, any value which includes a variable undergoes variable substitution before it is placed in the option hash.</p> <h3>Setting Environment Variables from Option Files</h3>
<p>Any variable of the form &quot;ENV{XYZ}&quot; will set the variable XYZ in the environment rather than in the options hash. Thus, the syntax</p>

<pre>  ENV{LD_LIBRARY_PATH} = ${prefix}/lib
</pre>
<p>will enhance the LD_LIBRARY_PATH appropriately.</p>
<p>Note that this only works for options set in an options file. It does not work for options set on the command line, from the environment itself, or from the program-supplied default.</p>
<p>Under some circumstances, the perl interpreter will need to be restarted in order to pick up the new LD_LIBRARY_PATH. In that case, you can include the special option</p>

<pre>  perl_restart = 1
</pre>
<p>An example of where this might be useful is for CGI scripts that use the DBI and DBD::Oracle because the Oracle libraries are dynamically linked at runtime.</p>
<p>NOTE: The other standard way to handle CGI scripts which require special environment variables to be set is with Apache directives in the httpd.conf or .htaccess files. i.e.</p>

<pre>  SetEnv LD_LIBRARY_PATH /home/oracle/oracle/product/10.2.0/oraclient/lib
  SetEnv ORACLE_HOME /home/oracle/oracle/product/10.2.0/oraclient
</pre>
<p>NOTE: Yet another standard way to handle CGI scripts which require an enhanced LD_LIBRARY_PATH specifically is to use the /etc/ld.so.conf file. Edit /etc/ld.so.conf and then run ldconfig (as root). This adds your specific path to the &quot;standard system places&quot; that are searched for shared libraries. This has nothing to do with App::Options or environment variables of course.</p> <h3>import and flush_imports</h3>
<p>After each option file is read, the special option &quot;flush_imports&quot; is checked. If set, the list of pending option files to be parsed is cleared, and the flush_imports option is also cleared.</p>
<p>This is useful if you do not want to inherit any of the option values defined in system-wide option files.</p>
<p>The special option &quot;import&quot; is checked next. If it is set, it is understood to be a list of option files (separated by /[,; ]+/) to be prepended to the list of pending option files. The import option itself is cleared.</p> <h3>Other Environment Variables and Defaults</h3>
<p>After command line options and option files have been parsed, all of the other options which are known to the program are checked for environment variables and defaults.</p>
<p>Options can be defined for the program with either the &quot;options&quot; arg or the &quot;option&quot; arg to the <b>init()</b> method (or a combination of both).</p>

<pre>    use App::Options (
        options =&gt; [ &quot;dbname&quot;, &quot;dbuser&quot;, &quot;dbpass&quot; ],
        option =&gt; {
            dbname =&gt; {
                env =&gt; &quot;DBNAME&quot;,
                default =&gt; &quot;devel&quot;,
            },
            dbuser =&gt; {
                env =&gt; &quot;DBUSER;DBI_USER&quot;,
            },
            dbpass =&gt; {
                env =&gt; &quot;&quot;, # password in %ENV is security breach
            },
        },
    );
</pre>
<p>For each option variable known, if the value is not already set, then the environment is checked, the default is checked, variable expansion is performed, and the value is entered into the option hash.</p> <h3>Special Option prefix</h3>
<p>The special option &quot;prefix&quot; is reconciled and finalized next.</p>
<p>Unless it was specified on the command line, the original &quot;prefix&quot; was autodetected. This may have resulted in a path which was technically correct but was different than intended due to symbolic linking on the file system.</p>
<p>Since the &quot;prefix&quot; variable may also be set in an option file, there may be a difference between the auto-detected &quot;prefix&quot; and the option file &quot;prefix&quot;. If this case occurs, the option file &quot;prefix&quot; is the one that is accepted as authoritative.</p> <h3>Special Option perlinc</h3>
<p>One of the primary design goals of App::Options was to be able to support multiple installations of software on a single machine.</p>
<p>Thus, you might have different versions of software installed under various directories such as</p>

<pre>    /usr/product1/1.0.0
    /usr/product1/1.1.0
    /usr/product1/2.1.5
</pre>
<p>Naturally, slightly different versions of your perl modules will be installed under each different &quot;prefix&quot; directory. When a program runs from /usr/product1/1.1.0/bin, the &quot;prefix&quot; will by &quot;/usr/product1/1.1.0&quot; and we want the @INC variable to be modified so that the appropriate perl modules are included from $prefix/lib/*.</p>
<p>This is where the &quot;perlinc&quot; option comes in.</p>
<p>If &quot;perlinc&quot; is set, it is understood to be a list of paths (separated by /[ ,;]+/) to be prepended to the @INC variable.</p>
<p>If &quot;perlinc&quot; is not set, &quot;$prefix/lib/perl5/$perlversion&quot; and &quot;$prefix/lib/perl5/site_perl/$perlversion&quot; are automatically prepended to the @INC variable as a best guess.</p> <h3>Special Option debug_options</h3>
<p>If the &quot;debug_options&quot; variable is set (often on the command line), the list of option files that was searched is printed out, the resulting list of variable values is printed out, and the resulting list of include directories (@INC) is printed out.</p> <h3>Version</h3>
<p>After all values have been parsed, various conditions are checked to see if the program should print diagnostic information rather than continue running. Two of these examples are --version and --help.</p>
<p>If the &quot;--version&quot; option is set on the command line, the version information for all loaded modules is printed, and the program is exited. (The version of a package/module is assumed to be the value of the $VERSION variable in that package. i.e. The version of the XYZ::Foo package is $XYZ::Foo::VERSION.)</p>

<pre> prog --version
</pre>
<p>Of course, this is all done implicitly in the BEGIN block (during &quot;use App::Options;&quot;). If your program tried to set $main::VERSION, it may not be set unless it is set explicitly in the BEGIN block.</p>

<pre> #!/usr/bin/perl
 BEGIN {
   $VERSION = &quot;1.12&quot;;
 }
 use App::Options;
</pre>
<p>This can be integrated with CVS file versioning using something like the following.</p>

<pre> #!/usr/bin/perl
 BEGIN {
   $VERSION = do { my @r=(q$Revision: 14478 $=~/\d+/g); sprintf &quot;%d.&quot;.&quot;%02d&quot;x$#r,@r};
 }
 use App::Options;
</pre>
<p>Furthermore, the version information about some modules that you might expect to have seen will not be printed because those modules have not yet been loaded. To fix this, use the --version_packages option (or set it in an option file). This option contains a comma-separated list of modules and/or module regular expressions. The modules are loaded, and the version information from all resulting packages that match any of the patterns is printed.</p>

<pre> prog --version --version_packages=CGI
 prog --version --version_packages=CGI,Template
</pre>
<p>This also cuts down on the miscellaneous modules (and pragmas) which might have cluttered up your view of the version information you were interested in. If you really wish to see version information for all modules, use the --version=all option.</p>

<pre> prog --version=all --version_packages=CGI,Template
</pre> <h3>Help and Validations</h3>
<p>If the &quot;-?&quot; or &quot;--help&quot; options were set on the command line, the usage statement is printed, and the program is exited.</p>
<p>Then each of the options which is defined may be validated.</p>
<p>If an option is designated as &quot;required&quot;, its value must be defined somewhere (although it may be the empty string). (If it is also required to be a non-empty string, a regex may be provided for the type, i.e. type =&gt; &quot;/./&quot;.)</p>
<p>If an option is designated as having a &quot;type&quot;, its value must either be undefined or match a specific regular expression.</p>

<pre>    Type       Regular Expression
    =========  =========================================
    string     (any)
    integer    /^-?[0-9_]+$/
    float      /^-?[0-9_]+\.?[0-9_]*([eE][+-]?[0-9_]+)?$/
          (or) /^-?\.[0-9_]+([eE][+-]?[0-9_]+)?$/
    boolean    /^[01]$/
    date       /^[0-9]{4}-[01][0-9]-[0-3][0-9]$/
    datetime   /^[0-9]{4}-[01][0-9]-[0-3][0-9] [0-2][0-9]:[0-5][0-9]:[0-5][0-9]$/
    time       /^[0-2][0-9]:[0-5][0-9]:[0-5][0-9]$/
    /regexp/   /regexp/
</pre>
<p>Note that an arbitrary regular expression may be designated as the &quot;type&quot; by enclosing it in slashes (i.e. &quot;/^[YN]$/&quot;).</p>
<p>If the options fail any of the &quot;required&quot; or &quot;type&quot; validation tests, the <b>App::Options::print_usage()</b> function is called to print out a usage statement and the program is exited.</p> <h2>USAGE TUTORIAL</h2> <h3>Getting Started</h3>
<p>Create a perl program called &quot;demo1&quot;.</p>

<pre>    #!/usr/bin/perl
    use App::Options;
    print &quot;Wow. Here are the options...\n&quot;;
    foreach (sort keys %App::options) {  # options appear here!
        printf(&quot;%-20s =&gt; %s\n&quot;, $_, $App::options{$_});
    }
</pre>
<p>Run it different kinds of ways to see how it responds.</p>

<pre>    demo1
    demo1 -x
    demo1 -x --verbose
    demo1 --x -verbose
    demo1 -x=5 --verbose=10 --foo=bar
    demo1 --help
    demo1 -x=8 --help
    demo1 -?
    demo1 --debug_options -?
    demo1 -x=5 --verbose=10 --foo=bar --debug_options -?
    demo1 --version
    demo1 --version --version_packages=CGI
</pre>
<p>Now create a copy of the program.</p>

<pre>    cp demo1 demo2
</pre>
<p>Start putting entries like the following</p>

<pre>    x = 7
    hello = world
    [demo2]
    verbose=3
    [/demo/]
    baz = foo
</pre>
<p>in the following files</p>

<pre>    $HOME/.app/demo1.conf
    $HOME/.app/demo2.conf
    $HOME/.app/app.conf
    demo1.conf  (same directory as the demo* programs)
    demo2.conf  (same directory as the demo* programs)
    app.conf    (same directory as the demo* programs)
    $PREFIX/etc/app/demo1.conf
    $PREFIX/etc/app/demo2.conf
    $PREFIX/etc/app/app.conf
    /etc/app/app.conf
</pre>
<p>and see how the programs respond in each different case.</p>
<p>Next set environment variables like the following and see how the programs respond.</p>

<pre>    export APP_X=14
    export APP_VERBOSE=7
    export APP_FOO=xyzzy
    export APP_HELLO=Plugh!
</pre>
<p>You are well on your way.</p> <h3>A Development Scenario</h3>
<p>Now let's imagine that we are writing a suite of programs which operate on a relational database. These programs are part of a larger system which goes through a development cycle of development, test, and production. Each step in the development cycle, the programs will run against different databases, but we don't want that to affect the code.</p>
<p>Let's suppose that we write a program which lists the customers in a customer table.</p>

<pre>    create table person (
        person_id      integer       not null auto_increment primary key,
        first_name     varchar(99)   null,
        last_name      varchar(99)   null,
        birth_dt       date          null,
        company_id     integer       null,
        wholesale_ind  char(1)       null,
        change_dttm    datetime      not null,
    );
</pre>
<p>We call this program &quot;listcust&quot;.</p>

<pre>    #!/usr/bin/perl -e
    use strict;
    use App::Options;
    use DBI;
    my $dsn = &quot;dbi:$App::options{dbdriver}:database=$App::options{dbname}&quot;;
    my $dbh = DBI-&gt;connect($dsn, $App::options{dbuser}, $App::options{dbpass});
    my $sql = &quot;select first_name, last_name, birth_dt, company_id, wholesale_ind, change_dttm from person&quot;;
    my $cust = $dbh-&gt;selectall_arrayref($sql);
    foreach my $row (@$cust) {
        printf(&quot;%-24 %-24 %s %9d %s\n&quot;, @$row);
    }
    $dbh-&gt;disconnect();
</pre>
<p>Then you can invoke this program with all of the command line options and everything works fine.</p>

<pre>    listcust --dbdriver=mysql --dbname=prod --dbuser=scott --dbpass=tiger
</pre>
<p>However, if you don't use all of the options, you will get a DBI error. Furthermore, &quot;listcust --help&quot; doesn't help very much. A system administrator confronting this problem would put the following lines into &quot;$PREFIX/etc/app/app.conf&quot; or &quot;$PREFIX/etc/app/listcust.conf&quot;.</p>

<pre>    dbdriver = mysql
    dbname   = prod
    dbuser   = scott
    dbpass   = tiger
</pre>
<p>If, however, your projects were not in the habit of using the PREFIX environment variable and the program is not installed in $PREFIX/bin, he would have to put the above lines in either the &quot;app.conf&quot; file or the &quot;listcust.conf&quot; file in the same directory as &quot;listcust&quot; or in the global &quot;/etc/app/app.conf&quot; option file.</p>
<p>A user (without privileges to the &quot;$PREFIX/etc/app&quot; directory or the directory in which &quot;listcust&quot; lives) would have to put the described lines into &quot;$HOME/.app/app.conf&quot; or &quot;$HOME/.app/listcust.conf&quot;.</p>
<p>Putting the options in any of those files would make &quot;--help&quot; print something intelligent.</p>
<p>A developer, however, might decide that the program should have some defaults.</p>

<pre>    use App::Options (
        option =&gt; {
            dbdriver =&gt; &quot;mysql&quot;,
            dbname   =&gt; &quot;prod&quot;,
            dbuser   =&gt; &quot;scott&quot;,
            dbpass   =&gt; &quot;tiger&quot;,
        },
    );
</pre>
<p>(This supplies defaults and also makes &quot;--help&quot; print something intelligent, regardless of whether there are any configuration files.)</p>
<p>If all you wanted to do was provide defaults for options, this format would be fine. However, there are other useful attributes of an option besides just the &quot;default&quot;. To use those, you generally would use the more complete form of the &quot;option&quot; arg.</p>

<pre>    use App::Options (
        option =&gt; {
            dbdriver =&gt; { default =&gt; &quot;mysql&quot;, },
            dbname   =&gt; { default =&gt; &quot;prod&quot;,  },
            dbuser   =&gt; { default =&gt; &quot;scott&quot;, },
            dbpass   =&gt; { default =&gt; &quot;tiger&quot;, },
        },
    );
</pre>
<p>Then we can indicate that these options are all required. If they are not provided, the program will not run.</p>
<p>Meanwhile, it makes no sense to provide a &quot;default&quot; for a password. We can remove the default, but if we ever tried to run the program without providing the password, it would not get past printing a &quot;usage&quot; statement.</p>

<pre>    use App::Options (
        option =&gt; {
            dbdriver =&gt; { required =&gt; 1, default =&gt; &quot;mysql&quot;, },
            dbname   =&gt; { required =&gt; 1, default =&gt; &quot;prod&quot;,  },
            dbuser   =&gt; { required =&gt; 1, default =&gt; &quot;scott&quot;, },
            dbpass   =&gt; { required =&gt; 1, },
        },
    );
</pre>
<p>We now might enhance the code in order to list only the customers which had certain attributes.</p>

<pre>    my $sql = &quot;select first_name, last_name, birth_dt, company_id, wholesale_ind, change_dttm from person&quot;;
    my (@where);
    push(@where, &quot;first_name like '%$App::options{first_name}%'&quot;)
        if ($App::options{first_name});
    push(@where, &quot;last_name like '%$App::options{last_name}%'&quot;)
        if ($App::options{last_name});
    push(@where, &quot;birth_dt = '$App::options{birth_dt}'&quot;)
        if ($App::options{birth_dt});
    push(@where, &quot;company_id = $App::options{company_id}&quot;)
        if ($App::options{company_id});
    push(@where, &quot;wholesale_ind = '$App::options{wholesale_ind}'&quot;)
        if ($App::options{wholesale_ind});
    push(@where, &quot;change_dttm &gt;= '$App::options{change_dttm}'&quot;)
        if ($App::options{change_dttm});
    if ($#where &gt; -1) {
        $sql .= &quot;\nwhere &quot; . join(&quot;\n  and &quot;, @where) . &quot;\n&quot;;
    }
    my $cust = $dbh-&gt;selectall_arrayref($sql);
</pre>
<p>The <b>init()</b> method call might be enhanced to look like this. Also, the order that the options are printed by &quot;--help&quot; can be set with the &quot;options&quot; argument. (Otherwise, they would print in alphabetical order.)</p>

<pre>    use App::Options (
        options =&gt; [ &quot;dbdriver&quot;, &quot;dbname&quot;, &quot;dbuser&quot;, &quot;dbpass&quot;,
            &quot;first_name&quot;, &quot;last_name&quot;, &quot;birth_dt&quot;, &quot;company_id&quot;,
            &quot;wholesale_ind&quot;, &quot;change_dttm&quot;,
        ],
        option =&gt; {
            dbdriver =&gt; {
                description =&gt; &quot;dbi driver name&quot;,
                default =&gt; &quot;mysql&quot;,
                env =&gt; &quot;DBDRIVER&quot;,  # use a different env variable
                required =&gt; 1,
            },
            dbname   =&gt; {
                description =&gt; &quot;database name&quot;,
                default =&gt; &quot;prod&quot;, 
                env =&gt; &quot;DBNAME&quot;,  # use a different env variable
                required =&gt; 1,
            },
            dbuser   =&gt; {
                description =&gt; &quot;database user&quot;,
                default =&gt; &quot;scott&quot;,
                env =&gt; &quot;DBUSER;DBI_USER&quot;,  # check both
                required =&gt; 1,
            },
            dbpass   =&gt; {
                description =&gt; &quot;database password&quot;,
                env =&gt; &quot;&quot;,  # disable env for password (insecure)
                required =&gt; 1,
                secure =&gt; 1,   # FYI. This is inferred by the fact that &quot;dbpass&quot;
                               # ends in &quot;pass&quot;, so it is not necessary.
            },
            first_name =&gt; {
                description =&gt; &quot;portion of customer's first name&quot;,
            },
            last_name  =&gt; {
                description =&gt; &quot;portion of customer's last name&quot;,
            },
            birth_dt   =&gt; {
                description =&gt; &quot;customer's birth date&quot;,
                type =&gt; &quot;date&quot;,
            },
            company_id =&gt; {
                description =&gt; &quot;customer's company ID&quot;,
                type =&gt; &quot;integer&quot;,
            },
            wholesale_ind =&gt; {
                description =&gt; &quot;indicator of wholesale customer&quot;,
                type =&gt; &quot;/^[YN]$/&quot;,
            },
            change_dttm =&gt; {
                description =&gt; &quot;changed-since date/time&quot;,
                type =&gt; &quot;datetime&quot;,
            },
        },
    );
</pre>
<p>It should be noted in the example above that the default environment variable name (&quot;APP_${varname}&quot;) has been overridden for some of the options. The &quot;dbname&quot; variable will be set from &quot;DBNAME&quot; instead of &quot;APP_DBNAME&quot;. The &quot;dbuser&quot; variable will be set from either &quot;DBUSER&quot; or &quot;DBI_USER&quot;.</p>
<p>It should also be noted that if only the order of the options rather than all of their attributes were desired, the following could have been used.</p>

<pre>    use App::Options (
        options =&gt; [ &quot;dbdriver&quot;, &quot;dbname&quot;, &quot;dbuser&quot;, &quot;dbpass&quot;,
            &quot;first_name&quot;, &quot;last_name&quot;, &quot;birth_dt&quot;, &quot;company_id&quot;,
            &quot;wholesale_ind&quot;, &quot;change_dttm&quot;,
        ],
    );
</pre>
<p>Using the &quot;options&quot; arg causes the options to be printed in the order given in the &quot;--help&quot; output. Then the remaining options defined in the &quot;option&quot; arg are printed in alphabetical order. All other options which are set on the command line or in option files are printed if the &quot;show_all&quot; option is set. This option is off by default if either the &quot;options&quot; arg or the &quot;option&quot; arg are supplied and on if neither are supplied.</p>
<p>If, for some reason, the program needed to put the options into a different option hash (instead of %App::options) or directly specify the option file to use (disregarding the standard option file search path), it may do so using the following syntax.</p>

<pre>    use App::Options (
        values =&gt; \%Mymodule::opts,
        option_file =&gt; &quot;/path/to/options.conf&quot;,
    );
</pre>
<p>If, for some reason, the program needs to inhibit one or more of the sources for options, it can do so with one of the following arguments. Of course, inhibiting all three would be a bit silly.</p>

<pre>    use App::Options (
        no_cmd_args =&gt; 1,
        no_option_file =&gt; 1,
        no_env_vars =&gt; 1,
    );
</pre> <h3>A Deployment Scenario</h3>
<p>Sometimes a software system gets deployed across many machines. You may wish to have a single option file set different values when it is deployed to different machines.</p>
<p>For this purpose, the automatic &quot;host&quot; and &quot;hostname&quot; values are useful. Suppose you have four servers named &quot;foo1&quot;, &quot;foo2&quot;, &quot;foo3&quot;, and &quot;foo4&quot;. You may wish the software to use different databases on each server. So app.conf might look like this.</p>

<pre>    [host=foo1] dbname = devel
    [host=foo2]
    dbname = test
    [host=foo3]
    dbname = prod
    [ALL]
    dbname = prod
</pre>
<p>Hopefully, that's enough to get you going.</p>
<p>I welcome all feedback, bug reports, and feature requests.</p> <h2>ACKNOWLEDGEMENTS</h2>
<pre> * (c) 2010 Stephen Adkins
 * Author:  Stephen Adkins &lt;spadkins@gmail.com&gt;
 * License: This is free software. It is licensed under the same terms as Perl itself.
</pre>
