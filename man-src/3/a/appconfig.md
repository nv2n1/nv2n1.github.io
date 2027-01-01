---
title: "AppConfig(3)"
name: "appconfig"
section: "3"
letter: "a"
url: "/docs/linux/man/3-appconfig/"
description: "AppConfig – Perl5 module for reading configuration files and parsing command line arguments."
---

<p>AppConfig – Perl5 module for reading configuration files and parsing command line arguments.</p> <h2>SYNOPSIS</h2>
<pre><code>    use AppConfig;
    # create a new AppConfig object
    my $config = AppConfig-&gt;new( \%cfg );
    # define a new variable
    $config-&gt;define( $varname =&gt; \%varopts );
    # create/define combined
    my $config = AppConfig-&gt;new( \%cfg, 
        $varname =&gt; \%varopts,
        $varname =&gt; \%varopts,
        ...
    );
    # set/get the value
    $config-&gt;set( $varname, $value );
    $config-&gt;get($varname);
    # shortcut form
    $config-&gt;varname($value);
    $config-&gt;varname;
    # read configuration file
    $config-&gt;file($file);
    # parse command line options
    $config-&gt;args(\@args);      # default to \@ARGV
    # advanced command line options with Getopt::Long
    $config-&gt;getopt(\@args);    # default to \@ARGV
    # parse CGI parameters (GET method)
    $config-&gt;cgi($query);       # default to $ENV{ QUERY_STRING }</code></pre><h2>OVERVIEW</h2>
<p>AppConfig is a Perl5 module for managing application configuration information. It maintains the state of any number of variables and provides methods for parsing configuration files, command line arguments and CGI script parameters.</p>
<p>Variables values may be set via configuration files. Variables may be flags (On/Off), take a single value, or take multiple values stored as a list or hash. The number of arguments a variable expects is determined by its configuration when defined.</p>

<pre>    # flags
    verbose 
    nohelp
    debug = On
    # single value
    home  = /home/abw/
    # multiple list value
    file = /tmp/file1
    file = /tmp/file2
    # multiple hash value
    book  camel = Programming Perl
    book  llama = Learning Perl
</pre>
<p>The '-' prefix can be used to reset a variable to its default value and the '+' prefix can be used to set it to 1</p>

<pre>    -verbose
    +debug
</pre>
<p>Variable, environment variable and tilde (home directory) expansions can be applied (selectively, if necessary) to the values read from configuration files:</p>

<pre>    home = ~                    # home directory
    nntp = ${NNTPSERVER}        # environment variable
    html = $home/html           # internal variables
    img  = $html/images
</pre>
<p>Configuration files may be arranged in blocks as per the style of Win32 &quot;INI&quot; files.</p>

<pre>    [file]
    site = kfs
    src  = ~/websrc/docs/$site
    lib  = ~/websrc/lib
    dest = ~/public_html/$site
    [page]
    header = $lib/header
    footer = $lib/footer
</pre>
<p>You can also use Perl's &quot;heredoc&quot; syntax to define a large block of text in a configuration file.</p>

<pre>    multiline = &lt;&lt;FOOBAR
    line 1
    line 2
    FOOBAR
    paths  exe  = &quot;${PATH}:${HOME}/.bin&quot;
    paths  link = &lt;&lt;'FOO'
    ${LD_LIBARRAY_PATH}:${HOME}/lib
    FOO
</pre>
<p>Variables may also be set by parsing command line arguments.</p>

<pre>    myapp -verbose -site kfs -file f1 -file f2
</pre>
<p>AppConfig provides a simple method (<b>args()</b>) for parsing command line arguments. A second method (<b>getopt()</b>) allows more complex argument processing by delegation to Johan Vroman's Getopt::Long module.</p>
<p>AppConfig also allows variables to be set by parameters passed to a CGI script via the URL (GET method).</p>

<pre>    http://www.nowhere.com/cgi-bin/myapp?verbose&amp;site=kfs
</pre> <h2>PREREQUISITES</h2>
<p>AppConfig requires Perl 5.005 or later.</p>
<p>The Getopt::Long and Test::More modules should be installed. If you are using a recent version of Perl (e.g. 5.8.0) then these should already be installed.</p> <h2>OBTAINING AND INSTALLING THE AppConfig MODULE BUNDLE</h2>
<p>The AppConfig module bundle is available from CPAN. As the 'perlmod' manual page explains:</p>

<pre>    CPAN stands for the Comprehensive Perl Archive Network.
    This is a globally replicated collection of all known Perl
    materials, including hundreds of unbundled modules.  
    [...]
    For an up-to-date listing of CPAN sites, see
    http://www.perl.com/perl/ or ftp://ftp.perl.com/perl/ .
</pre>
<p>Within the CPAN archive, AppConfig is in the category:</p>

<pre>    12) Option, Argument, Parameter and Configuration File Processing
</pre>
<p>The module is available in the following directories:</p>

<pre>    /modules/by-module/AppConfig/AppConfig-&lt;version&gt;.tar.gz
    /authors/id/ABW/AppConfig-&lt;version&gt;.tar.gz
</pre>
<p>AppConfig is distributed as a single gzipped tar archive file:</p>

<pre>    AppConfig-&lt;version&gt;.tar.gz
</pre>
<p>Note that &quot;&lt;version&gt;&quot; represents the current AppConfig version number, of the form &quot;n.nn&quot;, e.g. &quot;3.14&quot;. See the REVISION section below to determine the current version number for AppConfig.</p>
<p>Unpack the archive to create a AppConfig installation directory:</p>

<pre>    gunzip AppConfig-&lt;version&gt;.tar.gz
    tar xvf AppConfig-&lt;version&gt;.tar
</pre>
<p>'cd' into that directory, make, test and install the modules:</p>

<pre>    cd AppConfig-&lt;version&gt;
    perl Makefile.PL
    make
    make test
    make install
</pre>
<p>The 't' sub-directory contains a number of test scripts that are run when a 'make test' is run.</p>
<p>The 'make install' will install the module on your system. You may need administrator privileges to perform this task. If you install the module in a local directory (for example, by executing &quot;perl Makefile.PL LIB=~/lib&quot; in the above - see &quot;perldoc MakeMaker&quot; for full details), you will need to ensure that the PERL5LIB environment variable is set to include the location, or add a line to your scripts explicitly naming the library location:</p>

<pre>    use lib '/local/path/to/lib';
</pre>
<p>The 'examples' sub-directory contains some simple examples of using the AppConfig modules.</p> <h2>DESCRIPTION</h2> <h3>USING THE AppConfig MODULE</h3>
<p>To import and use the AppConfig module the following line should appear in your Perl script:</p>

<pre>     use AppConfig;
</pre>
<p>To import constants defined by the AppConfig module, specify the name of one or more of the constant or tag sets as parameters to &quot;use&quot;:</p>

<pre>    use AppConfig qw(:expand :argcount);
</pre>
<p>See &quot;CONSTANT DEFINITIONS&quot; below for more information on the constant tagsets defined by AppConfig.</p>
<p>AppConfig is implemented using object-oriented methods. A new AppConfig object is created and initialized using the <b>new()</b> method. This returns a reference to a new AppConfig object.</p>

<pre>    my $config = AppConfig-&gt;new();
</pre>
<p>This will create and return a reference to a new AppConfig object.</p>
<p>In doing so, the AppConfig object also creates an internal reference to an AppConfig::State object in which to store variable state. All arguments passed into the AppConfig constructor are passed directly to the AppConfig::State constructor.</p>
<p>The first (optional) parameter may be a reference to a hash array containing configuration information.</p>

<pre>    my $config = AppConfig-&gt;new( {
            CASE   =&gt; 1,
            ERROR  =&gt; \&amp;my_error,
            GLOBAL =&gt; { 
                    DEFAULT  =&gt; &quot;&lt;unset&gt;&quot;, 
                    ARGCOUNT =&gt; ARGCOUNT_ONE,
                },
        } );
</pre>
<p>See AppConfig::State for full details of the configuration options available. These are, in brief:</p>
<dl> 
<dt>CASE</dt> 
<dd>Used to set case sensitivity for variable names (default: off).</dd> 
<dt>CREATE</dt> 
<dd>Used to indicate that undefined variables should be created automatically (default: off).</dd> 
<dt>GLOBAL</dt> 
<dd>Reference to a hash array of global values used by default when defining variables. Valid global values are DEFAULT, ARGCOUNT, EXPAND, VALIDATE and ACTION.</dd> 
<dt>PEDANTIC</dt> 
<dd>Used to indicate that command line and configuration file parsing routines should return immediately on encountering an error.</dd> 
<dt>ERROR</dt> 
<dd>Used to provide a error handling routine. Arguments as per <b>printf()</b>.</dd>
</dl>
<p>Subsequent parameters may be variable definitions. These are passed to the <b>define()</b> method, described below in &quot;DEFINING VARIABLES&quot;.</p>

<pre>    my $config = AppConfig-&gt;new(&quot;foo&quot;, &quot;bar&quot;, &quot;baz&quot;);
    my $config = AppConfig-&gt;new( { CASE =&gt; 1 }, qw(foo bar baz) );
</pre>
<p>Note that any unresolved method calls to AppConfig are automatically delegated to the AppConfig::State object. In practice, it means that it is possible to treat the AppConfig object as if it were an AppConfig::State object:</p>

<pre>    # create AppConfig
    my $config = AppConfig-&gt;new('foo', 'bar');
    # methods get passed through to internal AppConfig::State
    $config-&gt;foo(100);
    $config-&gt;set('bar', 200);
    $config-&gt;define('baz');
    $config-&gt;baz(300);
</pre> <h3>DEFINING VARIABLES</h3>
<p>The define() method (delegated to AppConfig::State) is used to pre-declare a variable and specify its configuration.</p>

<pre>    $config-&gt;define(&quot;foo&quot;);
</pre>
<p>Variables may also be defined directly from the AppConfig <b>new()</b> constructor.</p>

<pre>    my $config = AppConfig-&gt;new(&quot;foo&quot;);
</pre>
<p>In both simple examples above, a new variable called &quot;foo&quot; is defined. A reference to a hash array may also be passed to specify configuration information for the variable:</p>

<pre>    $config-&gt;define(&quot;foo&quot;, {
            DEFAULT   =&gt; 99,
            ALIAS     =&gt; 'metavar1',
        });
</pre>
<p>Configuration items specified in the GLOBAL option to the module constructor are applied by default when variables are created. e.g.</p>

<pre>    my $config = AppConfig-&gt;new( { 
        GLOBAL =&gt; {
            DEFAULT  =&gt; &quot;&lt;undef&gt;&quot;,
            ARGCOUNT =&gt; ARGCOUNT_ONE,
        }
    } );
    $config-&gt;define(&quot;foo&quot;);
    $config-&gt;define(&quot;bar&quot;, { ARGCOUNT =&gt; ARGCOUNT_NONE } );
</pre>
<p>is equivalent to:</p>

<pre>    my $config = AppConfig-&gt;new();
    $config-&gt;define( &quot;foo&quot;, {
        DEFAULT  =&gt; &quot;&lt;undef&gt;&quot;,
        ARGCOUNT =&gt; ARGCOUNT_ONE,
    } );
    $config-&gt;define( &quot;bar&quot;, 
        DEFAULT  =&gt; &quot;&lt;undef&gt;&quot;,
        ARGCOUNT =&gt; ARGCOUNT_NONE,
    } );
</pre>
<p>Multiple variables may be defined in the same call to <b>define()</b>. Configuration hashes for variables can be omitted.</p>

<pre>    $config-&gt;define(&quot;foo&quot;, &quot;bar&quot; =&gt; { ALIAS = &quot;boozer&quot; }, &quot;baz&quot;);
</pre>
<p>See AppConfig::State for full details of the configuration options available when defining variables. These are, in brief:</p>
<dl> 
<dt>DEFAULT</dt> 
<dd>The default value for the variable (default: undef).</dd> 
<dt>ALIAS</dt> 
<dd>One or more (list reference or &quot;list|like|this&quot;) alternative names for the variable.</dd> 
<dt>ARGCOUNT</dt> 
<dd>Specifies the number and type of arguments that the variable expects. Constants in &quot;:argcount&quot; tag set define ARGCOUNT_NONE - simple on/off flag (default), ARGCOUNT_ONE - single value, ARGCOUNT_LIST - multiple values accessed via list reference, ARGCOUNT_HASH - hash table, &quot;key=value&quot;, accessed via hash reference.</dd> 
<dt>ARGS</dt> 
<dd>Used to provide an argument specification string to pass to Getopt::Long via AppConfig::Getopt. E.g. &quot;=i&quot;, &quot;:s&quot;, &quot;=s@&quot;. This can also be used to implicitly set the ARGCOUNT value (&quot;/^!/&quot; = ARGCOUNT_NONE, &quot;/@/&quot; = ARGCOUNT_LIST, &quot;/%/&quot; = ARGCOUNT_HASH, &quot;/[=:].*/&quot; = ARGCOUNT_ONE)</dd> 
<dt>EXPAND</dt> 
<dd>Specifies which variable expansion policies should be used when parsing configuration files. Constants in &quot;:expand&quot; tag set define:  <pre>    EXPAND_NONE - no expansion (default) 
    EXPAND_VAR  - expand C&lt;$var&gt; or C&lt;$(var)&gt; as other variables
    EXPAND_UID  - expand C&lt;~&gt; and C&lt;~uid&gt; as user's home directory 
    EXPAND_ENV - expand C&lt;${var}&gt; as environment variable
    EXPAND_ALL - do all expansions.
    </pre> </dd> 
<dt>VALIDATE</dt> 
<dd>Regex which the intended variable value should match or code reference which returns 1 to indicate successful validation (variable may now be set).</dd> 
<dt>ACTION</dt> 
<dd>Code reference to be called whenever variable value changes.</dd>
</dl> <h3>COMPACT FORMAT DEFINITION</h3>
<p>Variables can be specified using a compact format. This is identical to the specification format of Getopt::Long and is of the form:</p>

<pre>    &quot;name|alias|alias&lt;argopts&gt;&quot;
</pre>
<p>The first element indicates the variable name and subsequent ALIAS values may be added, each separated by a vertical bar '|'.</p>
<p>The &lt;argopts&gt; element indicates the ARGCOUNT value and may be one of the following;</p>

<pre>    !                  ARGCOUNT_NONE
    =s                 ARGCOUNT_ONE
    =s@                ARGCOUNT_LIST
    =s%                ARGCOUNT_HASH
</pre>
<p>Additional constructs supported by Getopt::Long may be specified instead of the &quot;=s&quot; element (e.g. &quot;=f&quot;). The entire &lt;argopts&gt; element is stored in the ARGS parameter for the variable and is passed intact to Getopt::Long when the <b>getopt()</b> method is called.</p>
<p>The following examples demonstrate use of the compact format, with their equivalent full specifications:</p>

<pre>    $config-&gt;define(&quot;foo|bar|baz!&quot;);
    $config-&gt;define(
            &quot;foo&quot; =&gt; { 
                ALIAS    =&gt; &quot;bar|baz&quot;, 
                ARGCOUNT =&gt; ARGCOUNT_NONE,
            });
    $config-&gt;define(&quot;name=s&quot;);
    $config-&gt;define(
            &quot;name&quot; =&gt; { 
                ARGCOUNT =&gt; ARGCOUNT_ONE,
            });
    $config-&gt;define(&quot;file|filelist|f=s@&quot;);
    $config-&gt;define(
            &quot;file&quot; =&gt; { 
                ALIAS    =&gt; &quot;filelist|f&quot;, 
                ARGCOUNT =&gt; ARGCOUNT_LIST,
            });
    $config-&gt;define(&quot;user|u=s%&quot;);
    $config-&gt;define(
            &quot;user&quot; =&gt; { 
                ALIAS    =&gt; &quot;u&quot;, 
                ARGCOUNT =&gt; ARGCOUNT_HASH,
            });
</pre>
<p>Additional configuration options may be specified by hash reference, as per normal. The compact definition format will override any configuration values provided for ARGS and ARGCOUNT.</p>

<pre>    $config-&gt;define(&quot;file|filelist|f=s@&quot;, { VALIDATE =&gt; \&amp;check_file } );
</pre> <h3>READING AND MODIFYING VARIABLE VALUES</h3>
<p>AppConfig defines two methods (via AppConfig::State) to manipulate variable values</p>

<pre>    set($variable, $value);
    get($variable);
</pre>
<p>Once defined, variables may be accessed directly as object methods where the method name is the same as the variable name. i.e.</p>

<pre>    $config-&gt;set(&quot;verbose&quot;, 1);
</pre>
<p>is equivalent to</p>

<pre>    $config-&gt;verbose(1);
</pre>
<p>Note that AppConfig defines the following methods:</p>

<pre>    new();
    file();
    args();
    getopt();
</pre>
<p>And also, through delegation to AppConfig::State:</p>

<pre>    define()
    get()
    set()
    varlist()
</pre>
<p>If you define a variable with one of the above names, you will not be able to access it directly as an object method. i.e.</p>

<pre>    $config-&gt;file();
</pre>
<p>This will call the <b>file()</b> method, instead of returning the value of the 'file' variable. You can work around this by explicitly calling <b>get()</b> and <b>set()</b> on a variable whose name conflicts:</p>

<pre>    $config-&gt;get('file');
</pre>
<p>or by defining a &quot;safe&quot; alias by which the variable can be accessed:</p>

<pre>    $config-&gt;define(&quot;file&quot;, { ALIAS =&gt; &quot;fileopt&quot; });
or
    $config-&gt;define(&quot;file|fileopt&quot;);
    ...
    $config-&gt;fileopt();
</pre>
<p>Without parameters, the current value of the variable is returned. If a parameter is specified, the variable is set to that value and the result of the <b>set()</b> operation is returned.</p>

<pre>    $config-&gt;age(29);        # sets 'age' to 29, returns 1 (ok)
    print $config-&gt;age();    # prints &quot;29&quot;
</pre>
<p>The <b>varlist()</b> method can be used to extract a number of variables into a hash array. The first parameter should be a regular expression used for matching against the variable names.</p>

<pre>    my %vars = $config-&gt;varlist(&quot;^file&quot;);   # all &quot;file*&quot; variables
</pre>
<p>A second parameter may be specified (any true value) to indicate that the part of the variable name matching the regex should be removed when copied to the target hash.</p>

<pre>    $config-&gt;file_name(&quot;/tmp/file&quot;);
    $config-&gt;file_path(&quot;/foo:/bar:/baz&quot;);
    my %vars = $config-&gt;varlist(&quot;^file_&quot;, 1);
    # %vars:
    #    name =&gt; /tmp/file
    #    path =&gt; &quot;/foo:/bar:/baz&quot;
</pre> <h3>READING CONFIGURATION FILES</h3>
<p>The AppConfig module provides a streamlined interface for reading configuration files with the AppConfig::File module. The <b>file()</b> method automatically loads the AppConfig::File module and creates an object to process the configuration file or files. Variables stored in the internal AppConfig::State are automatically updated with values specified in the configuration file.</p>

<pre>    $config-&gt;file($filename);
</pre>
<p>Multiple files may be passed to <b>file()</b> and should indicate the file name or be a reference to an open file handle or glob.</p>

<pre>    $config-&gt;file($filename, $filehandle, \*STDIN, ...);
</pre>
<p>The file may contain blank lines and comments (prefixed by '#') which are ignored. Continutation lines may be marked by ending the line with a '\'.</p>

<pre>    # this is a comment
    callsign = alpha bravo camel delta echo foxtrot golf hipowls \
               india juliet kilo llama mike november oscar papa  \
               quebec romeo sierra tango umbrella victor whiskey \
               x-ray yankee zebra
</pre>
<p>Variables that are simple flags and do not expect an argument (ARGCOUNT = ARGCOUNT_NONE) can be specified without any value. They will be set with the value 1, with any value explicitly specified (except &quot;0&quot; and &quot;off&quot;) being ignored. The variable may also be specified with a &quot;no&quot; prefix to implicitly set the variable to 0.</p>

<pre>    verbose                              # on  (1)
    verbose = 1                          # on  (1)
    verbose = 0                          # off (0)
    verbose off                          # off (0)
    verbose on                           # on  (1)
    verbose mumble                       # on  (1)
    noverbose                            # off (0)
</pre>
<p>Variables that expect an argument (ARGCOUNT = ARGCOUNT_ONE) will be set to whatever follows the variable name, up to the end of the current line (including any continuation lines). An optional equals sign may be inserted between the variable and value for clarity.</p>

<pre>    room = /home/kitchen     
    room   /home/bedroom
</pre>
<p>Each subsequent re-definition of the variable value overwrites the previous value.</p>

<pre>    print $config-&gt;room();               # prints &quot;/home/bedroom&quot;
</pre>
<p>Variables may be defined to accept multiple values (ARGCOUNT = ARGCOUNT_LIST). Each subsequent definition of the variable adds the value to the list of previously set values for the variable.</p>

<pre>    drink = coffee
    drink = tea
</pre>
<p>A reference to a list of values is returned when the variable is requested.</p>

<pre>    my $beverages = $config-&gt;drink();
    print join(&quot;, &quot;, @$beverages);      # prints &quot;coffee, tea&quot;
</pre>
<p>Variables may also be defined as hash lists (ARGCOUNT = ARGCOUNT_HASH). Each subsequent definition creates a new key and value in the hash array.</p>

<pre>    alias l=&quot;ls -CF&quot;
    alias e=&quot;emacs&quot;
</pre>
<p>A reference to the hash is returned when the variable is requested.</p>

<pre>    my $aliases = $config-&gt;alias();
    foreach my $k (keys %$aliases) {
        print &quot;$k =&gt; $aliases-&gt;{ $k }\n&quot;;
    }
</pre>
<p>The '-' prefix can be used to reset a variable to its default value and the '+' prefix can be used to set it to 1</p>

<pre>    -verbose
    +debug
</pre> <h3>VARIABLE EXPANSION</h3>
<p>Variable values may contain references to other AppConfig variables, environment variables and/or users' home directories. These will be expanded depending on the EXPAND value for each variable or the GLOBAL EXPAND value.</p>
<p>Three different expansion types may be applied:</p>

<pre>    bin = ~/bin          # expand '~' to home dir if EXPAND_UID
    tmp = ~abw/tmp       # as above, but home dir for user 'abw'
    perl = $bin/perl     # expand value of 'bin' variable if EXPAND_VAR
    ripl = $(bin)/ripl   # as above with explicit parens
    home = ${HOME}       # expand HOME environment var if EXPAND_ENV
</pre>
<p>See AppConfig::State for more information on expanding variable values.</p>
<p>The configuration files may have variables arranged in blocks. A block header, consisting of the block name in square brackets, introduces a configuration block. The block name and an underscore are then prefixed to the names of all variables subsequently referenced in that block. The block continues until the next block definition or to the end of the current file.</p>

<pre>    [block1]
    foo = 10             # block1_foo = 10
    [block2]
    foo = 20             # block2_foo = 20
</pre> <h3>PARSING COMMAND LINE OPTIONS</h3>
<p>There are two methods for processing command line options. The first, <b>args()</b>, is a small and efficient implementation which offers basic functionality. The second, <b>getopt()</b>, offers a more powerful and complete facility by delegating the task to Johan Vroman's Getopt::Long module. The trade-off between <b>args()</b> and <b>getopt()</b> is essentially one of speed/size against flexibility. Use as appropriate. Both implement on-demand loading of modules and incur no overhead until used.</p>
<p>The <b>args()</b> method is used to parse simple command line options. It automatically loads the AppConfig::Args module and creates an object to process the command line arguments. Variables stored in the internal AppConfig::State are automatically updated with values specified in the arguments.</p>
<p>The method should be passed a reference to a list of arguments to parse. The @ARGV array is used if <b>args()</b> is called without parameters.</p>

<pre>    $config-&gt;args(\@myargs);
    $config-&gt;args();               # uses @ARGV
</pre>
<p>Arguments are read and shifted from the array until the first is encountered that is not prefixed by '-' or '--'. At that point, the method returns 1 to indicate success, leaving any unprocessed arguments remaining in the list.</p>
<p>Each argument should be the name or alias of a variable prefixed by '-' or '--'. Arguments that are not prefixed as such (and are not an additional parameter to a previous argument) will cause a warning to be raised. If the PEDANTIC option is set, the method will return 0 immediately. With PEDANTIC unset (default), the method will continue to parse the rest of the arguments, returning 0 when done.</p>
<p>If the variable is a simple flag (ARGCOUNT = ARGCOUNT_NONE) then it is set to the value 1. The variable may be prefixed by &quot;no&quot; to set its value to 0.</p>

<pre>    myprog -verbose --debug -notaste     # $config-&gt;verbose(1)
                                         # $config-&gt;debug(1)
                                         # $config-&gt;taste(0)
</pre>
<p>Variables that expect an additional argument (ARGCOUNT != 0) will be set to the value of the argument following it.</p>

<pre>    myprog -f /tmp/myfile                # $config-&gt;file('/tmp/file');
</pre>
<p>Variables that expect multiple values (ARGCOUNT = ARGCOUNT_LIST or ARGCOUNT_HASH) will have successive values added each time the option is encountered.</p>

<pre>    myprog -file /tmp/foo -file /tmp/bar # $config-&gt;file('/tmp/foo')
                                         # $config-&gt;file('/tmp/bar')
    # file =&gt; [ '/tmp/foo', '/tmp/bar' ]
    myprog -door &quot;jim=Jim Morrison&quot; -door &quot;ray=Ray Manzarek&quot;
                                    # $config-&gt;door(&quot;jim=Jim Morrison&quot;);
                                    # $config-&gt;door(&quot;ray=Ray Manzarek&quot;);
    # door =&gt; { 'jim' =&gt; 'Jim Morrison', 'ray' =&gt; 'Ray Manzarek' }
</pre>
<p>See AppConfig::Args for further details on parsing command line arguments.</p>
<p>The <b>getopt()</b> method provides a way to use the power and flexibility of the Getopt::Long module to parse command line arguments and have the internal values of the AppConfig object updates automatically.</p>
<p>The first (non-list reference) parameters may contain a number of configuration string to pass to Getopt::Long::Configure. A reference to a list of arguments may additionally be passed or @ARGV is used by default.</p>

<pre>    $config-&gt;getopt();                       # uses @ARGV
    $config-&gt;getopt(\@myargs);
    $config-&gt;getopt(qw(auto_abbrev debug));  # uses @ARGV
    $config-&gt;getopt(qw(debug), \@myargs);
</pre>
<p>See Getopt::Long for details of the configuration options available.</p>
<p>The <b>getopt()</b> method constructs a specification string for each internal variable and then initializes Getopt::Long with these values. The specification string is constructed from the name, any aliases (delimited by a vertical bar '|') and the value of the ARGS parameter.</p>

<pre>    $config-&gt;define(&quot;foo&quot;, {
        ARGS  =&gt; &quot;=i&quot;,
        ALIAS =&gt; &quot;bar|baz&quot;,
    });
    # Getopt::Long specification: &quot;foo|bar|baz=i&quot;
</pre>
<p>Errors and warning generated by the Getopt::Long module are trapped and handled by the AppConfig error handler. This may be a user-defined routine installed with the ERROR configuration option.</p>
<p>Please note that the AppConfig::Getopt interface is still experimental and may not be 100% operational. This is almost undoubtedly due to problems in AppConfig::Getopt rather than Getopt::Long.</p> <h3>PARSING CGI PARAMETERS</h3>
<p>The <b>cgi()</b> method provides an interface to the AppConfig::CGI module for updating variable values based on the parameters appended to the URL for a CGI script. This is commonly known as the CGI &quot;GET&quot; method. The CGI &quot;POST&quot; method is currently not supported.</p>
<p>Parameter definitions are separated from the CGI script name by a question mark and from each other by ampersands. Where variables have specific values, these are appended to the variable with an equals sign:</p>

<pre>    http://www.here.com/cgi-bin/myscript?foo=bar&amp;baz=qux&amp;verbose
        # $config-&gt;foo('bar');
        # $config-&gt;baz('qux');
        # $config-&gt;verbose(1);
</pre>
<p>Certain values specified in a URL must be escaped in the appropriate manner (see CGI specifications at http://www.w3c.org/ for full details). The AppConfig::CGI module automatically unescapes the CGI query string to restore the parameters to their intended values.</p>

<pre>    http://where.com/mycgi?title=%22The+Wrong+Trousers%22
    # $config-&gt;title('&quot;The Wrong Trousers&quot;');
</pre>
<p>Please be considerate of the security implications of providing writable access to script variables via CGI.</p>

<pre>    http://rebel.alliance.com/cgi-bin/...
        .../send_report?file=%2Fetc%2Fpasswd&amp;email=darth%40empire.com
</pre>
<p>To avoid any accidental or malicious changing of &quot;private&quot; variables, define only the &quot;public&quot; variables before calling the <b>cgi()</b> (or any other) method. Further variables can subsequently be defined which can not be influenced by the CGI parameters.</p>

<pre>    $config-&gt;define('verbose', 'debug')
    $config-&gt;cgi();             # can only set verbose and debug
    $config-&gt;define('email', 'file');
    $config-&gt;file($cfgfile);    # can set verbose, debug, email + file
</pre> <h2>CONSTANT DEFINITIONS</h2>
<p>A number of constants are defined by the AppConfig module. These may be accessed directly (e.g. AppConfig::EXPAND_VARS) or by first importing them into the caller's package. Constants are imported by specifying their names as arguments to &quot;use AppConfig&quot; or by importing a set of constants identified by its &quot;tag set&quot; name.</p>

<pre>    use AppConfig qw(ARGCOUNT_NONE ARGCOUNT_ONE);
    use AppConfig qw(:argcount);
</pre>
<p>The following tag sets are defined:</p>
<dl> 
<dt>:expand</dt> 
<dd>The ':expand' tagset defines the following constants:  <pre>    EXPAND_NONE
    EXPAND_VAR
    EXPAND_UID 
    EXPAND_ENV
    EXPAND_ALL       # EXPAND_VAR | EXPAND_UID | EXPAND_ENV
    EXPAND_WARN
    </pre> <p>See AppConfig::File for full details of the use of these constants.</p> </dd> 
<dt>:argcount</dt> 
<dd>The ':argcount' tagset defines the following constants:  <pre>    ARGCOUNT_NONE
    ARGCOUNT_ONE
    ARGCOUNT_LIST 
    ARGCOUNT_HASH
    </pre> <p>See AppConfig::State for full details of the use of these constants.</p> </dd>
</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilbowers/AppConfig&gt;</p> <h2>AUTHOR</h2>
<p>Andy Wardley, &lt;abw@wardley.org&gt;</p>
<p>With contributions from Dave Viner, Ijon Tichy, Axel Gerstmair and many others whose names have been lost to the sands of time (reminders welcome).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2007 Andy Wardley. All Rights Reserved.</p>
<p>Copyright (C) 1997,1998 Canon Research Centre Europe Ltd.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>AppConfig::State, AppConfig::File, AppConfig::Args, AppConfig::Getopt, AppConfig::CGI, Getopt::Long</p>
