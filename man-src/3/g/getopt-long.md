---
title: "Getopt::Long(3)"
name: "getopt-long"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-long/"
description: "Getopt::Long – Extended processing of command line options"
---

<p>Getopt::Long – Extended processing of command line options</p> <h2>SYNOPSIS</h2>
<pre><code>  use Getopt::Long;
  my $data   = "file.dat";
  my $length = 24;
  my $verbose;
  GetOptions ("length=i" =&gt; \$length,    # numeric
              "file=s"   =&gt; \$data,      # string
              "verbose"  =&gt; \$verbose)   # flag
  or die("Error in command line arguments\n");</code></pre><h2>DESCRIPTION</h2>
<p>The Getopt::Long module implements an extended getopt function called <b>GetOptions()</b>. It parses the command line from @ARGV, recognizing and removing specified options and their possible values.</p>
<p>This function adheres to the POSIX syntax for command line options, with GNU extensions. In general, this means that options have long names instead of single letters, and are introduced with a double dash &quot;--&quot;. Support for bundling of command line options, as was the case with the more traditional single-letter approach, is provided but not enabled by default.</p> <h2>Command Line Options, an Introduction</h2>
<p>Command line operated programs traditionally take their arguments from the command line, for example filenames or other information that the program needs to know. Besides arguments, these programs often take command line <i>options</i> as well. Options are not necessary for the program to work, hence the name 'option', but are used to modify its default behaviour. For example, a program could do its job quietly, but with a suitable option it could provide verbose information about what it did.</p>
<p>Command line options come in several flavours. Historically, they are preceded by a single dash &quot;-&quot;, and consist of a single letter.</p>

<pre>    -l -a -c
</pre>
<p>Usually, these single-character options can be bundled:</p>

<pre>    -lac
</pre>
<p>Options can have values, the value is placed after the option character. Sometimes with whitespace in between, sometimes not:</p>

<pre>    -s 24 -s24
</pre>
<p>Due to the very cryptic nature of these options, another style was developed that used long names. So instead of a cryptic &quot;-l&quot; one could use the more descriptive &quot;--long&quot;. To distinguish between a bundle of single-character options and a long one, two dashes are used to precede the option name. Early implementations of long options used a plus &quot;+&quot; instead. Also, option values could be specified either like</p>

<pre>    --size=24
</pre>
<p>or</p>

<pre>    --size 24
</pre>
<p>The &quot;+&quot; form is now obsolete and strongly deprecated.</p> <h2>Getting Started with Getopt::Long</h2>
<p>Getopt::Long is the Perl5 successor of &quot;newgetopt.pl&quot;. This was the first Perl module that provided support for handling the new style of command line options, in particular long option names, hence the Perl5 name Getopt::Long. This module also supports single-character options and bundling.</p>
<p>To use Getopt::Long from a Perl program, you must include the following line in your Perl program:</p>

<pre>    use Getopt::Long;
</pre>
<p>This will load the core of the Getopt::Long module and prepare your program for using it. Most of the actual Getopt::Long code is not loaded until you really call one of its functions.</p>
<p>In the default configuration, options names may be abbreviated to uniqueness, case does not matter, and a single dash is sufficient, even for long option names. Also, options may be placed between non-option arguments. See &quot;Configuring Getopt::Long&quot; for more details on how to configure Getopt::Long.</p> <h3>Simple options</h3>
<p>The most simple options are the ones that take no values. Their mere presence on the command line enables the option. Popular examples are:</p>

<pre>    --all --verbose --quiet --debug
</pre>
<p>Handling simple options is straightforward:</p>

<pre>    my $verbose = '';   # option variable with default value (false)
    my $all = '';       # option variable with default value (false)
    GetOptions ('verbose' =&gt; \$verbose, 'all' =&gt; \$all);
</pre>
<p>The call to <b>GetOptions()</b> parses the command line arguments that are present in @ARGV and sets the option variable to the value 1 if the option did occur on the command line. Otherwise, the option variable is not touched. Setting the option value to true is often called <i>enabling</i> the option.</p>
<p>The option name as specified to the <b>GetOptions()</b> function is called the option <i>specification</i>. Later we'll see that this specification can contain more than just the option name. The reference to the variable is called the option <i>destination</i>.</p>
<p><b>GetOptions()</b> will return a true value if the command line could be processed successfully. Otherwise, it will write error messages using <b>die()</b> and <b>warn()</b>, and return a false result.</p> <h3>A little bit less simple options</h3>
<p>Getopt::Long supports two useful variants of simple options: <i>negatable</i> options and <i>incremental</i> options.</p>
<p>A negatable option is specified with an exclamation mark &quot;!&quot; after the option name:</p>

<pre>    my $verbose = '';   # option variable with default value (false)
    GetOptions ('verbose!' =&gt; \$verbose);
</pre>
<p>Now, using &quot;--verbose&quot; on the command line will enable $verbose, as expected. But it is also allowed to use &quot;--noverbose&quot;, which will disable $verbose by setting its value to 0. Using a suitable default value, the program can find out whether $verbose is false by default, or disabled by using &quot;--noverbose&quot;.</p>
<p>(If both &quot;--verbose&quot; and &quot;--noverbose&quot; are given, whichever is given last takes precedence.)</p>
<p>An incremental option is specified with a plus &quot;+&quot; after the option name:</p>

<pre>    my $verbose = '';   # option variable with default value (false)
    GetOptions ('verbose+' =&gt; \$verbose);
</pre>
<p>Using &quot;--verbose&quot; on the command line will increment the value of $verbose. This way the program can keep track of how many times the option occurred on the command line. For example, each occurrence of &quot;--verbose&quot; could increase the verbosity level of the program.</p> <h3>Mixing command line option with other arguments</h3>
<p>Usually programs take command line options as well as other arguments, for example, file names. It is good practice to always specify the options first, and the other arguments last. Getopt::Long will, however, allow the options and arguments to be mixed and 'filter out' all the options before passing the rest of the arguments to the program. To stop Getopt::Long from processing further arguments, insert a double dash &quot;--&quot; on the command line:</p>

<pre>    --size 24 -- --all
</pre>
<p>In this example, &quot;--all&quot; will <i>not</i> be treated as an option, but passed to the program unharmed, in @ARGV.</p> <h3>Options with values</h3>
<p>For options that take values it must be specified whether the option value is required or not, and what kind of value the option expects.</p>
<p>Three kinds of values are supported: integer numbers, floating point numbers, and strings.</p>
<p>If the option value is required, Getopt::Long will take the command line argument that follows the option and assign this to the option variable. If, however, the option value is specified as optional, this will only be done if that value does not look like a valid command line option itself.</p>

<pre>    my $tag = '';       # option variable with default value
    GetOptions ('tag=s' =&gt; \$tag);
</pre>
<p>In the option specification, the option name is followed by an equals sign &quot;=&quot; and the letter &quot;s&quot;. The equals sign indicates that this option requires a value. The letter &quot;s&quot; indicates that this value is an arbitrary string. Other possible value types are &quot;i&quot; for integer values, and &quot;f&quot; for floating point values. Using a colon &quot;:&quot; instead of the equals sign indicates that the option value is optional. In this case, if no suitable value is supplied, string valued options get an empty string '' assigned, while numeric options are set to 0.</p>
<p>(If the same option appears more than once on the command line, the last given value is used. If you want to take all the values, see below.)</p> <h3>Options with multiple values</h3>
<p>Options sometimes take several values. For example, a program could use multiple directories to search for library files:</p>

<pre>    --library lib/stdlib --library lib/extlib
</pre>
<p>To accomplish this behaviour, simply specify an array reference as the destination for the option:</p>

<pre>    GetOptions (&quot;library=s&quot; =&gt; \@libfiles);
</pre>
<p>Alternatively, you can specify that the option can have multiple values by adding a &quot;@&quot;, and pass a reference to a scalar as the destination:</p>

<pre>    GetOptions (&quot;library=s@&quot; =&gt; \$libfiles);
</pre>
<p>Used with the example above, @libfiles c.q. @$libfiles would contain two strings upon completion: &quot;lib/stdlib&quot; and &quot;lib/extlib&quot;, in that order. It is also possible to specify that only integer or floating point numbers are acceptable values.</p>
<p>Often it is useful to allow comma-separated lists of values as well as multiple occurrences of the options. This is easy using Perl's <b>split()</b> and <b>join()</b> operators:</p>

<pre>    GetOptions (&quot;library=s&quot; =&gt; \@libfiles);
    @libfiles = split(/,/,join(',',@libfiles));
</pre>
<p>Of course, it is important to choose the right separator string for each purpose.</p>
<p>Warning: What follows is an experimental feature.</p>
<p>Options can take multiple values at once, for example</p>

<pre>    --coordinates 52.2 16.4 --rgbcolor 255 255 149
</pre>
<p>This can be accomplished by adding a repeat specifier to the option specification. Repeat specifiers are very similar to the &quot;{...}&quot; repeat specifiers that can be used with regular expression patterns. For example, the above command line would be handled as follows:</p>

<pre>    GetOptions('coordinates=f{2}' =&gt; \@coor, 'rgbcolor=i{3}' =&gt; \@color);
</pre>
<p>The destination for the option must be an array or array reference.</p>
<p>It is also possible to specify the minimal and maximal number of arguments an option takes. &quot;foo=s{2,4}&quot; indicates an option that takes at least two and at most 4 arguments. &quot;foo=s{1,}&quot; indicates one or more values; &quot;foo:s{,}&quot; indicates zero or more option values.</p> <h3>Options with hash values</h3>
<p>If the option destination is a reference to a hash, the option will take, as value, strings of the form <i>key</i>&quot;=&quot;<i>value</i>. The value will be stored with the specified key in the hash.</p>

<pre>    GetOptions (&quot;define=s&quot; =&gt; \%defines);
</pre>
<p>Alternatively you can use:</p>

<pre>    GetOptions (&quot;define=s%&quot; =&gt; \$defines);
</pre>
<p>When used with command line options:</p>

<pre>    --define os=linux --define vendor=redhat
</pre>
<p>the hash %defines (or %$defines) will contain two keys, &quot;os&quot; with value &quot;linux&quot; and &quot;vendor&quot; with value &quot;redhat&quot;. It is also possible to specify that only integer or floating point numbers are acceptable values. The keys are always taken to be strings.</p> <h3>User-defined subroutines to handle options</h3>
<p>Ultimate control over what should be done when (actually: each time) an option is encountered on the command line can be achieved by designating a reference to a subroutine (or an anonymous subroutine) as the option destination. When <b>GetOptions()</b> encounters the option, it will call the subroutine with two or three arguments. The first argument is the name of the option. (Actually, it is an object that stringifies to the name of the option.) For a scalar or array destination, the second argument is the value to be stored. For a hash destination, the second argument is the key to the hash, and the third argument the value to be stored. It is up to the subroutine to store the value, or do whatever it thinks is appropriate.</p>
<p>A trivial application of this mechanism is to implement options that are related to each other. For example:</p>

<pre>    my $verbose = '';   # option variable with default value (false)
    GetOptions ('verbose' =&gt; \$verbose,
                'quiet'   =&gt; sub { $verbose = 0 });
</pre>
<p>Here &quot;--verbose&quot; and &quot;--quiet&quot; control the same variable $verbose, but with opposite values.</p>
<p>If the subroutine needs to signal an error, it should call <b>die()</b> with the desired error message as its argument. <b>GetOptions()</b> will catch the <b>die()</b>, issue the error message, and record that an error result must be returned upon completion.</p>
<p>If the text of the error message starts with an exclamation mark &quot;!&quot; it is interpreted specially by <b>GetOptions()</b>. There is currently one special command implemented: die(&quot;!FINISH&quot;) will cause <b>GetOptions()</b> to stop processing options, as if it encountered a double dash &quot;--&quot;.</p>
<p>Here is an example of how to access the option name and value from within a subroutine:</p>

<pre>    GetOptions ('opt=i' =&gt; \&amp;handler);
    sub handler {
        my ($opt_name, $opt_value) = @_;
        print(&quot;Option name is $opt_name and value is $opt_value\n&quot;);
    }
</pre> <h3>Options with multiple names</h3>
<p>Often it is user friendly to supply alternate mnemonic names for options. For example &quot;--height&quot; could be an alternate name for &quot;--length&quot;. Alternate names can be included in the option specification, separated by vertical bar &quot;|&quot; characters. To implement the above example:</p>

<pre>    GetOptions ('length|height=f' =&gt; \$length);
</pre>
<p>The first name is called the <i>primary</i> name, the other names are called <i>aliases</i>. When using a hash to store options, the key will always be the primary name.</p>
<p>Multiple alternate names are possible.</p> <h3>Case and abbreviations</h3>
<p>Without additional configuration, <b>GetOptions()</b> will ignore the case of option names, and allow the options to be abbreviated to uniqueness.</p>

<pre>    GetOptions ('length|height=f' =&gt; \$length, &quot;head&quot; =&gt; \$head);
</pre>
<p>This call will allow &quot;--l&quot; and &quot;--L&quot; for the length option, but requires a least &quot;--hea&quot; and &quot;--hei&quot; for the head and height options.</p> <h3>Summary of Option Specifications</h3>
<p>Each option specifier consists of two parts: the name specification and the argument specification.</p>
<p>The name specification contains the name of the option, optionally followed by a list of alternative names separated by vertical bar characters. The name is made up of alphanumeric characters, hyphens, underscores. If &quot;pass_through&quot; is disabled, a period is also allowed in option names.</p>

<pre>    length            option name is &quot;length&quot;
    length|size|l     name is &quot;length&quot;, aliases are &quot;size&quot; and &quot;l&quot;
</pre>
<p>The argument specification is optional. If omitted, the option is considered boolean, a value of 1 will be assigned when the option is used on the command line.</p>
<p>The argument specification can be</p>
<dl> 
<dt>!</dt> 
<dd>The option does not take an argument and may be negated by prefixing it with &quot;no&quot; or &quot;no-&quot;. E.g. &quot;foo!&quot; will allow &quot;--foo&quot; (a value of 1 will be assigned) as well as &quot;--nofoo&quot; and &quot;--no-foo&quot; (a value of 0 will be assigned). If the option has aliases, this applies to the aliases as well. <p>Using negation on a single letter option when bundling is in effect is pointless and will result in a warning.</p> </dd> 
<dt>+</dt> 
<dd>The option does not take an argument and will be incremented by 1 every time it appears on the command line. E.g. &quot;more+&quot;, when used with &quot;--more --more --more&quot;, will increment the value three times, resulting in a value of 3 (provided it was 0 or undefined at first). <p>The &quot;+&quot; specifier is ignored if the option destination is not a scalar.</p> </dd> 
<dt>= <i>type</i> [ <i>desttype</i> ] [ <i>repeat</i> ]</dt> 
<dd>The option requires an argument of the given type. Supported types are:</dd>
</dl> <dl> 
<dt>s</dt> 
<dd>String. An arbitrary sequence of characters. It is valid for the argument to start with &quot;-&quot; or &quot;--&quot;.</dd> 
<dt>i</dt> 
<dd>Integer. An optional leading plus or minus sign, followed by a sequence of digits.</dd> 
<dt>o</dt> 
<dd>Extended integer, Perl style. This can be either an optional leading plus or minus sign, followed by a sequence of digits, or an octal string (a zero, optionally followed by '0', '1', .. '7'), or a hexadecimal string (&quot;0x&quot; followed by '0' .. '9', 'a' .. 'f', case insensitive), or a binary string (&quot;0b&quot; followed by a series of '0' and '1').</dd> 
<dt>f</dt> 
<dd>Real number. For example 3.14, -6.23E24 and so on.</dd>
</dl> <p>The <i>desttype</i> can be &quot;@&quot; or &quot;%&quot; to specify that the option is list or a hash valued. This is only needed when the destination for the option value is not otherwise specified. It should be omitted when not needed.</p>
<p>The <i>repeat</i> specifies the number of values this option takes per occurrence on the command line. It has the format &quot;{&quot; [ <i>min</i> ] [ &quot;,&quot; [ <i>max</i> ] ] &quot;}&quot;.</p>
<p><i>min</i> denotes the minimal number of arguments. It defaults to 1 for options with &quot;=&quot; and to 0 for options with &quot;:&quot;, see below. Note that <i>min</i> overrules the &quot;=&quot; / &quot;:&quot; semantics.</p>
<p><i>max</i> denotes the maximum number of arguments. It must be at least <i>min</i>. If <i>max</i> is omitted, <i>but the comma is not</i>, there is no upper bound to the number of argument values taken.</p> <dl> 
<dt>: <i>type</i> [ <i>desttype</i> ]</dt> 
<dd>Like &quot;=&quot;, but designates the argument as optional. If omitted, an empty string will be assigned to string values options, and the value zero to numeric options. <p>Note that if a string argument starts with &quot;-&quot; or &quot;--&quot;, it will be considered an option on itself.</p> </dd> 
<dt>: <i>number</i> [ <i>desttype</i> ]</dt> 
<dd>Like &quot;:i&quot;, but if the value is omitted, the <i>number</i> will be assigned. <p>If the <i>number</i> is octal, hexadecimal or binary, behaves like &quot;:o&quot;.</p> </dd> 
<dt>: + [ <i>desttype</i> ]</dt> 
<dd>Like &quot;:i&quot;, but if the value is omitted, the current value for the option will be incremented.</dd>
</dl> <h2>Advanced Possibilities</h2> <h3>Object oriented interface</h3>
<p>See Getopt::Long::Parser.</p> <h3>Callback object</h3>
<p>In version 2.37 the first argument to the callback function was changed from string to object. This was done to make room for extensions and more detailed control. The object stringifies to the option name so this change should not introduce compatibility problems.</p>
<p>The callback object has the following methods:</p>
<dl> 
<dt>name</dt> 
<dd>The name of the option, unabbreviated. For an option with multiple names it return the first (canonical) name.</dd> 
<dt>given</dt> 
<dd>The name of the option as actually used, unabbreveated.</dd>
</dl> <h3>Thread Safety</h3>
<p>Getopt::Long is thread safe when using ithreads as of Perl 5.8. It is <i>not</i> thread safe when using the older (experimental and now obsolete) threads implementation that was added to Perl 5.005.</p> <h3>Documentation and help texts</h3>
<p>Getopt::Long encourages the use of Pod::Usage to produce help messages. For example:</p>

<pre>    use Getopt::Long;
    use Pod::Usage;
    my $man = 0;
    my $help = 0;
    GetOptions('help|?' =&gt; \$help, man =&gt; \$man) or pod2usage(2);
    pod2usage(1) if $help;
    pod2usage(-exitval =&gt; 0, -verbose =&gt; 2) if $man;
    __END__
    =head1 NAME
    sample - Using Getopt::Long and Pod::Usage
    =head1 SYNOPSIS
    sample [options] [file ...]
     Options:
       -help            brief help message
       -man             full documentation
    =head1 OPTIONS
    =over 8
    =item B&lt;-help&gt;
    Print a brief help message and exits.
    =item B&lt;-man&gt;
    Prints the manual page and exits.
    =back
    =head1 DESCRIPTION
    B&lt;This program&gt; will read the given input file(s) and do something
    useful with the contents thereof.
    =cut
</pre>
<p>See Pod::Usage for details.</p> <h3>Parsing options from an arbitrary array</h3>
<p>By default, GetOptions parses the options that are present in the global array @ARGV. A special entry &quot;GetOptionsFromArray&quot; can be used to parse options from an arbitrary array.</p>

<pre>    use Getopt::Long qw(GetOptionsFromArray);
    $ret = GetOptionsFromArray(\@myopts, ...);
</pre>
<p>When used like this, options and their possible values are removed from @myopts, the global @ARGV is not touched at all.</p>
<p>The following two calls behave identically:</p>

<pre>    $ret = GetOptions( ... );
    $ret = GetOptionsFromArray(\@ARGV, ... );
</pre>
<p>This also means that a first argument hash reference now becomes the second argument:</p>

<pre>    $ret = GetOptions(\%opts, ... );
    $ret = GetOptionsFromArray(\@ARGV, \%opts, ... );
</pre> <h3>Parsing options from an arbitrary string</h3>
<p>A special entry &quot;GetOptionsFromString&quot; can be used to parse options from an arbitrary string.</p>

<pre>    use Getopt::Long qw(GetOptionsFromString);
    $ret = GetOptionsFromString($string, ...);
</pre>
<p>The contents of the string are split into arguments using a call to &quot;Text::ParseWords::shellwords&quot;. As with &quot;GetOptionsFromArray&quot;, the global @ARGV is not touched.</p>
<p>It is possible that, upon completion, not all arguments in the string have been processed. &quot;GetOptionsFromString&quot; will, when called in list context, return both the return status and an array reference to any remaining arguments:</p>

<pre>    ($ret, $args) = GetOptionsFromString($string, ... );
</pre>
<p>If any arguments remain, and &quot;GetOptionsFromString&quot; was not called in list context, a message will be given and &quot;GetOptionsFromString&quot; will return failure.</p>
<p>As with GetOptionsFromArray, a first argument hash reference now becomes the second argument. See the next section.</p> <h3>Storing options values in a hash</h3>
<p>Sometimes, for example when there are a lot of options, having a separate variable for each of them can be cumbersome. <b>GetOptions()</b> supports, as an alternative mechanism, storing options values in a hash.</p>
<p>To obtain this, a reference to a hash must be passed <i>as the first</i> <i>argument</i> to <b>GetOptions()</b>. For each option that is specified on the command line, the option value will be stored in the hash with the option name as key. Options that are not actually used on the command line will not be put in the hash, on other words, exists($h{option}) (or <b>defined()</b>) can be used to test if an option was used. The drawback is that warnings will be issued if the program runs under &quot;use strict&quot; and uses $h{option} without testing with <b>exists()</b> or <b>defined()</b> first.</p>

<pre>    my %h = ();
    GetOptions (\%h, 'length=i');       # will store in $h{length}
</pre>
<p>For options that take list or hash values, it is necessary to indicate this by appending an &quot;@&quot; or &quot;%&quot; sign after the type:</p>

<pre>    GetOptions (\%h, 'colours=s@');     # will push to @{$h{colours}}
</pre>
<p>To make things more complicated, the hash may contain references to the actual destinations, for example:</p>

<pre>    my $len = 0;
    my %h = ('length' =&gt; \$len);
    GetOptions (\%h, 'length=i');       # will store in $len
</pre>
<p>This example is fully equivalent with:</p>

<pre>    my $len = 0;
    GetOptions ('length=i' =&gt; \$len);   # will store in $len
</pre>
<p>Any mixture is possible. For example, the most frequently used options could be stored in variables while all other options get stored in the hash:</p>

<pre>    my $verbose = 0;                    # frequently referred
    my $debug = 0;                      # frequently referred
    my %h = ('verbose' =&gt; \$verbose, 'debug' =&gt; \$debug);
    GetOptions (\%h, 'verbose', 'debug', 'filter', 'size=i');
    if ( $verbose ) { ... }
    if ( exists $h{filter} ) { ... option 'filter' was specified ... }
</pre> <h3>Bundling</h3>
<p>With bundling it is possible to set several single-character options at once. For example if &quot;a&quot;, &quot;v&quot; and &quot;x&quot; are all valid options,</p>

<pre>    -vax
</pre>
<p>will set all three.</p>
<p>Getopt::Long supports three styles of bundling. To enable bundling, a call to Getopt::Long::Configure is required.</p>
<p>The simplest style of bundling can be enabled with:</p>

<pre>    Getopt::Long::Configure (&quot;bundling&quot;);
</pre>
<p>Configured this way, single-character options can be bundled but long options (and any of their auto-abbreviated shortened forms) <b>must</b> always start with a double dash &quot;--&quot; to avoid ambiguity. For example, when &quot;vax&quot;, &quot;a&quot;, &quot;v&quot; and &quot;x&quot; are all valid options,</p>

<pre>    -vax
</pre>
<p>will set &quot;a&quot;, &quot;v&quot; and &quot;x&quot;, but</p>

<pre>    --vax
</pre>
<p>will set &quot;vax&quot;.</p>
<p>The second style of bundling lifts this restriction. It can be enabled with:</p>

<pre>    Getopt::Long::Configure (&quot;bundling_override&quot;);
</pre>
<p>Now, &quot;-vax&quot; will set the option &quot;vax&quot;.</p>
<p>In all of the above cases, option values may be inserted in the bundle. For example:</p>

<pre>    -h24w80
</pre>
<p>is equivalent to</p>

<pre>    -h 24 -w 80
</pre>
<p>A third style of bundling allows only values to be bundled with options. It can be enabled with:</p>

<pre>    Getopt::Long::Configure (&quot;bundling_values&quot;);
</pre>
<p>Now, &quot;-h24&quot; will set the option &quot;h&quot; to 24, but option bundles like &quot;-vxa&quot; and &quot;-h24w80&quot; are flagged as errors.</p>
<p>Enabling &quot;bundling_values&quot; will disable the other two styles of bundling.</p>
<p>When configured for bundling, single-character options are matched case sensitive while long options are matched case insensitive. To have the single-character options matched case insensitive as well, use:</p>

<pre>    Getopt::Long::Configure (&quot;bundling&quot;, &quot;ignorecase_always&quot;);
</pre>
<p>It goes without saying that bundling can be quite confusing.</p> <h3>The lonesome dash</h3>
<p>Normally, a lone dash &quot;-&quot; on the command line will not be considered an option. Option processing will terminate (unless &quot;permute&quot; is configured) and the dash will be left in @ARGV.</p>
<p>It is possible to get special treatment for a lone dash. This can be achieved by adding an option specification with an empty name, for example:</p>

<pre>    GetOptions ('' =&gt; \$stdio);
</pre>
<p>A lone dash on the command line will now be a legal option, and using it will set variable $stdio.</p> <h3>Argument callback</h3>
<p>A special option 'name' &quot;&lt;&gt;&quot; can be used to designate a subroutine to handle non-option arguments. When <b>GetOptions()</b> encounters an argument that does not look like an option, it will immediately call this subroutine and passes it one parameter: the argument name.</p>
<p>For example:</p>

<pre>    my $width = 80;
    sub process { ... }
    GetOptions ('width=i' =&gt; \$width, '&lt;&gt;' =&gt; \&amp;process);
</pre>
<p>When applied to the following command line:</p>

<pre>    arg1 --width=72 arg2 --width=60 arg3
</pre>
<p>This will call process(&quot;arg1&quot;) while $width is 80, process(&quot;arg2&quot;) while $width is 72, and process(&quot;arg3&quot;) while $width is 60.</p>
<p>This feature requires configuration option <b>permute</b>, see section &quot;Configuring Getopt::Long&quot;.</p> <h2>Configuring Getopt::Long</h2>
<p>Getopt::Long can be configured by calling subroutine <b>Getopt::Long::Configure()</b>. This subroutine takes a list of quoted strings, each specifying a configuration option to be enabled, e.g. &quot;ignore_case&quot;. To disable, prefix with &quot;no&quot; or &quot;no_&quot;, e.g. &quot;no_ignore_case&quot;. Case does not matter. Multiple calls to <b>Configure()</b> are possible.</p>
<p>Alternatively, as of version 2.24, the configuration options may be passed together with the &quot;use&quot; statement:</p>

<pre>    use Getopt::Long qw(:config no_ignore_case bundling);
</pre>
<p>The following options are available:</p>
<dl> 
<dt>default</dt> 
<dd>This option causes all configuration options to be reset to their default values.</dd> 
<dt>posix_default</dt> 
<dd>This option causes all configuration options to be reset to their default values as if the environment variable POSIXLY_CORRECT had been set.</dd> 
<dt>auto_abbrev</dt> 
<dd>Allow option names to be abbreviated to uniqueness. Default is enabled unless environment variable POSIXLY_CORRECT has been set, in which case &quot;auto_abbrev&quot; is disabled.</dd> 
<dt>getopt_compat</dt> 
<dd>Allow &quot;+&quot; to start options. Default is enabled unless environment variable POSIXLY_CORRECT has been set, in which case &quot;getopt_compat&quot; is disabled.</dd> 
<dt>gnu_compat</dt> 
<dd>&quot;gnu_compat&quot; controls whether &quot;--opt=&quot; is allowed, and what it should do. Without &quot;gnu_compat&quot;, &quot;--opt=&quot; gives an error. With &quot;gnu_compat&quot;, &quot;--opt=&quot; will give option &quot;opt&quot; an empty value. This is the way GNU <b>getopt_long()</b> does it. <p>Note that for options with optional arguments, &quot;--opt value&quot; is still accepted, even though GNU <b>getopt_long()</b> requires writing &quot;--opt=value&quot; in this case.</p> </dd> 
<dt>gnu_getopt</dt> 
<dd>This is a short way of setting &quot;gnu_compat&quot; &quot;bundling&quot; &quot;permute&quot; &quot;no_getopt_compat&quot;. With &quot;gnu_getopt&quot;, command line handling should be reasonably compatible with GNU <b>getopt_long()</b>.</dd> 
<dt>require_order</dt> 
<dd>Whether command line arguments are allowed to be mixed with options. Default is disabled unless environment variable POSIXLY_CORRECT has been set, in which case &quot;require_order&quot; is enabled. <p>See also &quot;permute&quot;, which is the opposite of &quot;require_order&quot;.</p> </dd> 
<dt>permute</dt> 
<dd>Whether command line arguments are allowed to be mixed with options. Default is enabled unless environment variable POSIXLY_CORRECT has been set, in which case &quot;permute&quot; is disabled. Note that &quot;permute&quot; is the opposite of &quot;require_order&quot;. <p>If &quot;permute&quot; is enabled, this means that</p>  <pre>    --foo arg1 --bar arg2 arg3
    </pre> <p>is equivalent to</p>  <pre>    --foo --bar arg1 arg2 arg3
    </pre> <p>If an argument callback routine is specified, @ARGV will always be empty upon successful return of <b>GetOptions()</b> since all options have been processed. The only exception is when &quot;--&quot; is used:</p>  <pre>    --foo arg1 --bar arg2 -- arg3
    </pre> <p>This will call the callback routine for arg1 and arg2, and then terminate <b>GetOptions()</b> leaving &quot;arg3&quot; in @ARGV.</p> <p>If &quot;require_order&quot; is enabled, options processing terminates when the first non-option is encountered.</p>  <pre>    --foo arg1 --bar arg2 arg3
    </pre> <p>is equivalent to</p>  <pre>    --foo -- arg1 --bar arg2 arg3
    </pre> <p>If &quot;pass_through&quot; is also enabled, options processing will terminate at the first unrecognized option, or non-option, whichever comes first.</p> </dd> 
<dt>bundling (default: disabled)</dt> 
<dd>Enabling this option will allow single-character options to be bundled. To distinguish bundles from long option names, long options (and any of their auto-abbreviated shortened forms) <i>must</i> be introduced with &quot;--&quot; and bundles with &quot;-&quot;. <p>Note that, if you have options &quot;a&quot;, &quot;l&quot; and &quot;all&quot;, and auto_abbrev enabled, possible arguments and option settings are:</p>  <pre>    using argument               sets option(s)
    ------------------------------------------
    -a, --a                      a
    -l, --l                      l
    -al, -la, -ala, -all,...     a, l
    --al, --all                  all
    </pre> <p>The surprising part is that &quot;--a&quot; sets option &quot;a&quot; (due to auto completion), not &quot;all&quot;.</p> <p>Note: disabling &quot;bundling&quot; also disables &quot;bundling_override&quot;.</p> </dd> 
<dt>bundling_override (default: disabled)</dt> 
<dd>If &quot;bundling_override&quot; is enabled, bundling is enabled as with &quot;bundling&quot; but now long option names override option bundles. <p>Note: disabling &quot;bundling_override&quot; also disables &quot;bundling&quot;.</p> <p><b>Note:</b> Using option bundling can easily lead to unexpected results, especially when mixing long options and bundles. Caveat emptor.</p> </dd> 
<dt>ignore_case (default: enabled)</dt> 
<dd>If enabled, case is ignored when matching option names. If, however, bundling is enabled as well, single character options will be treated case-sensitive. <p>With &quot;ignore_case&quot;, option specifications for options that only differ in case, e.g., &quot;foo&quot; and &quot;Foo&quot;, will be flagged as duplicates.</p> <p>Note: disabling &quot;ignore_case&quot; also disables &quot;ignore_case_always&quot;.</p> </dd> 
<dt>ignore_case_always (default: disabled)</dt> 
<dd>When bundling is in effect, case is ignored on single-character options also. <p>Note: disabling &quot;ignore_case_always&quot; also disables &quot;ignore_case&quot;.</p> </dd> 
<dt>auto_version (default:disabled)</dt> 
<dd>Automatically provide support for the <b>--version</b> option if the application did not specify a handler for this option itself. <p>Getopt::Long will provide a standard version message that includes the program name, its version (if $main::VERSION is defined), and the versions of Getopt::Long and Perl. The message will be written to standard output and processing will terminate.</p> <p>&quot;auto_version&quot; will be enabled if the calling program explicitly specified a version number higher than 2.32 in the &quot;use&quot; or &quot;require&quot; statement.</p> </dd> 
<dt>auto_help (default:disabled)</dt> 
<dd>Automatically provide support for the <b>--help</b> and <b>-?</b> options if the application did not specify a handler for this option itself. <p>Getopt::Long will provide a help message using module Pod::Usage. The message, derived from the SYNOPSIS POD section, will be written to standard output and processing will terminate.</p> <p>&quot;auto_help&quot; will be enabled if the calling program explicitly specified a version number higher than 2.32 in the &quot;use&quot; or &quot;require&quot; statement.</p> </dd> 
<dt>pass_through (default: disabled)</dt> 
<dd>With &quot;pass_through&quot; anything that is unknown, ambiguous or supplied with an invalid option will not be flagged as an error. Instead the unknown option(s) will be passed to the catchall &quot;&lt;&gt;&quot; if present, otherwise through to @ARGV. This makes it possible to write wrapper scripts that process only part of the user supplied command line arguments, and pass the remaining options to some other program. <p>If &quot;require_order&quot; is enabled, options processing will terminate at the first unrecognized option, or non-option, whichever comes first and all remaining arguments are passed to @ARGV instead of the catchall &quot;&lt;&gt;&quot; if present. However, if &quot;permute&quot; is enabled instead, results can become confusing.</p> <p>Note that the options terminator (default &quot;--&quot;), if present, will also be passed through in @ARGV.</p> </dd> 
<dt>prefix</dt> 
<dd>The string that starts options. If a constant string is not sufficient, see &quot;prefix_pattern&quot;.</dd> 
<dt>prefix_pattern</dt> 
<dd>A Perl pattern that identifies the strings that introduce options. Default is &quot;--|-|\+&quot; unless environment variable POSIXLY_CORRECT has been set, in which case it is &quot;--|-&quot;.</dd> 
<dt>long_prefix_pattern</dt> 
<dd>A Perl pattern that allows the disambiguation of long and short prefixes. Default is &quot;--&quot;. <p>Typically you only need to set this if you are using nonstandard prefixes and want some or all of them to have the same semantics as '--' does under normal circumstances.</p> <p>For example, setting prefix_pattern to &quot;--|-|\+|\/&quot; and long_prefix_pattern to &quot;--|\/&quot; would add Win32 style argument handling.</p> </dd> 
<dt>debug (default: disabled)</dt> 
<dd>Enable debugging output.</dd>
</dl> <h2>Exportable Methods</h2>
<dl> 
<dt>VersionMessage</dt> 
<dd>This subroutine provides a standard version message. Its argument can be:</dd>
</dl> <ul> <li>A string containing the text of a message to print <i>before</i> printing the standard message.</li> <li>A numeric value corresponding to the desired exit status.</li> <li>A reference to a hash.</li>
</ul> <p>If more than one argument is given then the entire argument list is assumed to be a hash. If a hash is supplied (either as a reference or as a list) it should contain one or more elements with the following keys:</p>
<dl> 
<dt>&quot;-message&quot;</dt> 
 
<dt>&quot;-msg&quot;</dt> 
<dd>The text of a message to print immediately prior to printing the program's usage message.</dd> 
<dt>&quot;-exitval&quot;</dt> 
<dd>The desired exit status to pass to the <b>exit()</b> function. This should be an integer, or else the string &quot;NOEXIT&quot; to indicate that control should simply be returned without terminating the invoking process.</dd> 
<dt>&quot;-output&quot;</dt> 
<dd>A reference to a filehandle, or the pathname of a file to which the usage message should be written. The default is &quot;\*STDERR&quot; unless the exit value is less than 2 (in which case the default is &quot;\*STDOUT&quot;).</dd>
</dl> <p>You cannot tie this routine directly to an option, e.g.:</p>

<pre>    GetOptions(&quot;version&quot; =&gt; \&amp;VersionMessage);
</pre>
<p>Use this instead:</p>

<pre>    GetOptions(&quot;version&quot; =&gt; sub { VersionMessage() });
</pre> <dl> 
<dt>HelpMessage</dt> 
<dd>This subroutine produces a standard help message, derived from the program's POD section SYNOPSIS using Pod::Usage. It takes the same arguments as <b>VersionMessage()</b>. In particular, you cannot tie it directly to an option, e.g.:  <pre>    GetOptions(&quot;help&quot; =&gt; \&amp;HelpMessage);
    </pre> <p>Use this instead:</p>  <pre>    GetOptions(&quot;help&quot; =&gt; sub { HelpMessage() });
    </pre> </dd>
</dl> <h2>Return values and Errors</h2>
<p>Configuration errors and errors in the option definitions are signalled using <b>die()</b> and will terminate the calling program unless the call to <b>Getopt::Long::GetOptions()</b> was embedded in &quot;eval { ... }&quot;, or <b>die()</b> was trapped using $SIG{__DIE__}.</p>
<p>GetOptions returns true to indicate success. It returns false when the function detected one or more errors during option parsing. These errors are signalled using <b>warn()</b> and can be trapped with $SIG{__WARN__}.</p> <h2>Legacy</h2>
<p>The earliest development of &quot;newgetopt.pl&quot; started in 1990, with Perl version 4. As a result, its development, and the development of Getopt::Long, has gone through several stages. Since backward compatibility has always been extremely important, the current version of Getopt::Long still supports a lot of constructs that nowadays are no longer necessary or otherwise unwanted. This section describes briefly some of these 'features'.</p> <h3>Default destinations</h3>
<p>When no destination is specified for an option, GetOptions will store the resultant value in a global variable named &quot;opt_&quot;<i>XXX</i>, where <i>XXX</i> is the primary name of this option. When a program executes under &quot;use strict&quot; (recommended), these variables must be pre-declared with <b>our()</b>.</p>

<pre>    our $opt_length = 0;
    GetOptions ('length=i');    # will store in $opt_length
</pre>
<p>To yield a usable Perl variable, characters that are not part of the syntax for variables are translated to underscores. For example, &quot;--fpp-struct-return&quot; will set the variable $opt_fpp_struct_return. Note that this variable resides in the namespace of the calling program, not necessarily &quot;main&quot;. For example:</p>

<pre>    GetOptions (&quot;size=i&quot;, &quot;sizes=i@&quot;);
</pre>
<p>with command line &quot;-size 10 -sizes 24 -sizes 48&quot; will perform the equivalent of the assignments</p>

<pre>    $opt_size = 10;
    @opt_sizes = (24, 48);
</pre> <h3>Alternative option starters</h3>
<p>A string of alternative option starter characters may be passed as the first argument (or the first argument after a leading hash reference argument).</p>

<pre>    my $len = 0;
    GetOptions ('/', 'length=i' =&gt; $len);
</pre>
<p>Now the command line may look like:</p>

<pre>    /length 24 -- arg
</pre>
<p>Note that to terminate options processing still requires a double dash &quot;--&quot;.</p>
<p><b>GetOptions()</b> will not interpret a leading &quot;&lt;&gt;&quot; as option starters if the next argument is a reference. To force &quot;&lt;&quot; and &quot;&gt;&quot; as option starters, use &quot;&gt;&lt;&quot;. Confusing? Well, <b>using a starter</b> <b>argument is strongly deprecated</b> anyway.</p> <h3>Configuration variables</h3>
<p>Previous versions of Getopt::Long used variables for the purpose of configuring. Although manipulating these variables still work, it is strongly encouraged to use the &quot;Configure&quot; routine that was introduced in version 2.17. Besides, it is much easier.</p> <h2>Tips and Techniques</h2> <h3>Pushing multiple values in a hash option</h3>
<p>Sometimes you want to combine the best of hashes and arrays. For example, the command line:</p>

<pre>  --list add=first --list add=second --list add=third
</pre>
<p>where each successive 'list add' option will push the value of add into array ref $list-&gt;{'add'}. The result would be like</p>

<pre>  $list-&gt;{add} = [qw(first second third)];
</pre>
<p>This can be accomplished with a destination routine:</p>

<pre>  GetOptions('list=s%' =&gt;
               sub { push(@{$list{$_[1]}}, $_[2]) });
</pre> <h2>Troubleshooting</h2> <h3>GetOptions does not return a false result when an option is not supplied</h3>
<p>That's why they're called 'options'.</p> <h3>GetOptions does not split the command line correctly</h3>
<p>The command line is not split by GetOptions, but by the command line interpreter (CLI). On Unix, this is the shell. On Windows, it is COMMAND.COM or CMD.EXE. Other operating systems have other CLIs.</p>
<p>It is important to know that these CLIs may behave different when the command line contains special characters, in particular quotes or backslashes. For example, with Unix shells you can use single quotes (&quot;'&quot;) and double quotes (&quot;&quot;&quot;) to group words together. The following alternatives are equivalent on Unix:</p>

<pre>    &quot;two words&quot;
    'two words'
    two\ words
</pre>
<p>In case of doubt, insert the following statement in front of your Perl program:</p>

<pre>    print STDERR (join(&quot;|&quot;,@ARGV),&quot;\n&quot;);
</pre>
<p>to verify how your CLI passes the arguments to the program.</p> <h3>Undefined subroutine &amp;main::GetOptions called</h3>
<p>Are you running Windows, and did you write</p>

<pre>    use GetOpt::Long;
</pre>
<p>(note the capital 'O')?</p> <h3>How do I put a &quot;-?&quot; option into a Getopt::Long?</h3>
<p>You can only obtain this using an alias, and Getopt::Long of at least version 2.13.</p>

<pre>    use Getopt::Long;
    GetOptions (&quot;help|?&quot;);    # -help and -? will both set $opt_help
</pre>
<p>Other characters that can't appear in Perl identifiers are also supported in aliases with Getopt::Long of at version 2.39. Note that the characters &quot;!&quot;, &quot;|&quot;, &quot;+&quot;, &quot;=&quot;, and &quot;:&quot; can only appear as the first (or only) character of an alias.</p>
<p>As of version 2.32 Getopt::Long provides auto-help, a quick and easy way to add the options --help and -? to your program, and handle them.</p>
<p>See &quot;auto_help&quot; in section &quot;Configuring Getopt::Long&quot;.</p> <h2>AUTHOR</h2>
<p>Johan Vromans &lt;jvromans@squirrel.nl&gt;</p> <h2>COPYRIGHT AND DISCLAIMER</h2>
<p>This program is Copyright 1990,2015,2023 by Johan Vromans. This program is free software; you can redistribute it and/or modify it under the terms of the Perl Artistic License or the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>If you do not have a copy of the GNU General Public License write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
