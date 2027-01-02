---
title: "Getopt::ArgParse(3)"
name: "getopt-argparse"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-argparse/"
description: "Getopt::ArgParse – Parsing command line arguments with a richer and more user-friendly API interface, similar to Python's argparse but with perlish extras."
---

<p>Getopt::ArgParse – Parsing command line arguments with a richer and more user-friendly API interface, similar to Python's argparse but with perlish extras.</p>
<p>In particular, the modules provides the following features:</p>

<pre>  - generating usage messages
  - storing parsed arg values in an object, which can be also used to
    load configuration values from files and therefore the ability for
    applications to combine configurations in a single interface
  - A more user-friendly interface to specify arguments, such as
    argument types, argument values split, etc.
  - Subcommand parsing, such svn &lt;command&gt;
  - Supporting both flag based named arguments and positional arguments
</pre> <h2>VERSION</h2>
<p>version 1.0.6</p> <h2>SYNOPSIS</h2>
<pre><code> use Getopt::ArgParse;
 $ap = Getopt::ArgParse-&gt;new_parser(
        prog        =&gt; 'MyProgramName',
        description =&gt; 'This is a program',
    epilog      =&gt; 'This appears at the bottom of usage',
 );
 # Parse an option: '--foo value' or '-f value'
 $ap-&gt;add_arg('--foo', '-f', required =&gt; 1);
 # Parse a boolean: '--bool' or '-b' using a different name from
 # the option
 $ap-&gt;add_arg('--bool', '-b', type =&gt; 'Bool', dest =&gt; 'boo');
 # Parse a positonal option.
 # But in this case, better using subcommand. See below
 $ap-&gt;add_arg('command', required =&gt; 1);
 # $ns is also accessible via $ap-&gt;namespace
 $ns = $ap-&gt;parse_args(split(' ', 'test -f 1 -b'));
 say $ns-&gt;command; # 'test'
 say $ns-&gt;foo;     # false
 say $ns-&gt;boo;     # false
 say $ns-&gt;no_boo;   # true - 'no_' is added for boolean options
 # You can continue to add arguments and parse them again
 # $ap-&gt;namespace is accumulatively populated
 # Parse an Array type option and split the value into an array of values
 $ap-&gt;add_arg('--emails', type =&gt; 'Array', split =&gt; ',');
 $ns = $ap-&gt;parse_args(split(' ', '--emails a@perl.org,b@perl.org,c@perl.org'));
 # Because this is an array option, this also allows you to specify the
 # option multiple times and splitting
 $ns = $ap-&gt;parse_args(split(' ', '--emails a@perl.org,b@perl.org --emails c@perl.org'));
 # Below will print: a@perl.org|b@perl.org|c@perl.org|a@perl.org|b@perl.org|c@perl.org
 # Because Array types are appended
 say join('|', $ns-&gt;emails);
 # Parse an option as key,value pairs
 $ap-&gt;add_arg('--param', type =&gt; 'Pair', split =&gt; ',');
 $ns = $ap-&gt;parse_args(split(' ', '--param a=1,b=2,c=3'));
 say $ns-&gt;param-&gt;{a}; # 1
 say $ns-&gt;param-&gt;{b}; # 2
 say $ns-&gt;param-&gt;{c}; # 3
 # You can use choice to restrict values
 $ap-&gt;add_arg('--env', choices =&gt; [ 'dev', 'prod' ],);
 # or use case-insensitive choices
 # Override the previous option with reset
 $ap-&gt;add_arg('--env', choices_i =&gt; [ 'dev', 'prod' ], reset =&gt; 1);
 # or use a coderef
 # Override the previous option
 $ap-&gt;add_args(
        '--env',
        choices =&gt; sub {
                die "--env invalid values" if $_[0] !~ /^(dev|prod)$/i;
        },
    reset =&gt; 1,
 );
 # subcommands
 $ap-&gt;add_subparsers(title =&gt; 'subcommands'); # Must be called to initialize subcommand parsing
 $list_parser = $ap-&gt;add_parser(
         'list',
         help =&gt; 'List directory entries',
         description =&gt; 'A multiple paragraphs long description.',
 );
 $list_parser-&gt;add_args(
   [
     '--verbose', '-v',
      type =&gt; 'Count',
      help =&gt; 'Verbosity',
   ],
   [
     '--depth',
      help =&gt; 'depth',
   ],
 );
 $ns = $ap-&gt;parse_args(split(' ', 'list -v'));
 say $ns-&gt;current_command(); # current_command stores list,
                             # Don't use this name for your own option
 $ns =$ap-&gt;parse_args(split(' ', 'help list')); # This will print the usage for the list command
 # help subcommand is automatically added for you
 say $ns-&gt;help_command(); # list
 # Copy parsing
 $common_args = Getopt::ArgParse-&gt;new_parser();
 $common_args-&gt;add_args(
   [
     '--dry-run',
      type =&gt; 'Bool',
      help =&gt; 'Dry run',
   ],
 );
 $sp = $ap-&gt;add_parser(
   'remove',
   aliases =&gt; [qw(rm)],           # prog remove or prog rm
   parents =&gt; [ $command_args ],  # prog rm --dry-run
 );
 # Or copy explicitly
 $sp = $ap-&gt;add_parser(
   'copy',
   aliases =&gt; [qw(cp)],           # prog remove or prog rm
 );
 $sp-&gt;copy_args($command_parser); # You can also copy_parsers() but in this case
                                  # $common_parser doesn't have subparsers</code></pre><h2>DESCRIPTIOIN</h2>
<p>Getopt::ArgParse, Getopt::ArgParse::Parser and related classes together aim to provide user-friendly interfaces for writing command-line interfaces. A user should be able to use it without looking up the document most of the time. It allows applications to define argument specifications and it will parse them out of @AGRV by default or a command line if provided. It implements both named arguments, using Getopt::Long for parsing, and positional arguments. The class also generates help and usage messages.</p>
<p>The parser has a namespace property, which is an object of ArgParser::Namespace. The parsed argument values are stored in this namespace property. Moreover, the values are stored accumulatively when <b>parse_args()</b> is called multiple times.</p>
<p>Though inspired by Python's argparse and names and ideas are borrowed from it, there is a lot of difference from the Python one.</p> <h3>Getopt::ArgParser::Parser</h3>
<p>This is the underlying parser that does the heavylifting.</p>
<p>Getopt::ArgParse::Parser is a Moo class.</p>
<p><i>Constructor</i></p>

<pre>  my $parser = Getopt::ArgParse-&gt;new_parser(
    help        =&gt; 'short description',
    description =&gt; 'long description',
  );
</pre>
<p>The former calls Getopt::ArgParser::Parser-&gt;new to create a parser object. The parser constructor accepts the following parameters.</p>
<p>All parsers are created with a predefined Bool option --help|-h. The program can choose to reset it, though.</p>
<ul> <li>prog <p>The program's name. Default $0.</p> </li> <li>help <p>A short description of the program.</p> </li> <li>description <p>A long description of the program.</p> </li> <li>namespace <p>An object of Getopt::ArgParse::Namespace. An empty namespace is created if not provided. The parsed values are stored in it, and they can be refered to by their argument names as the namespace's properties, e.g. $parser-&gt;namespace-&gt;boo. See also Getopt::ArgParse::Namespace</p> </li> <li>parser_configs <p>The Getopt::Long configurations. See also Getopt::Long</p> </li> <li>parents <p>Parent parsents, whose argument and subparser specifications the new parser will copy. See <b>copy()</b> below</p> </li> <li>error_prefix <p>Customize the message prefixed to error messages thrown by Getop::ArgParse, default to 'Getopt::ArgParse: '</p> </li> <li>print_usage_if_help <p>Set this to false to not display usage messages even if --help is on or the subcommand help is called. The default behavior is to display usage messages if help is set.</p> </li>
</ul>
<p><i>add_arg, add_argument, add_args, and add_arguments</i></p>

<pre>  $parser-&gt;add_args(
    [ '--foo', required =&gt; 1, type =&gt; 'Array', split =&gt; ',' ],
    [ 'boo', required =&gt; 1, nargs =&gt; '+' ],
  );
</pre>
<p>The object method, arg_arg or the longer version add_argument, defines the specification of an argument. It accepts the following parameters.</p>
<p>add_args or <b>add_arguments()</b> is to add multiple multiple arguments.</p>
<ul> <li>name or flags <p>Either a name or a list of option strings, e.g. foo or -f, --foo.</p> <p>If dest is not specified, the name or the first option without leading dashes will be used as the name for retrieving values. If a name is given, this argument is a positional argument. Otherwise, it's an option argument.</p> <p>Hyphens can be used in names and flags, but they will be replaced with underscores '_' when used as option names. For example:</p>  <pre>    $parser-&gt;add_argument( [ '--dry-run', type =&gt; 'Bool' ]);
    # command line: prog --dry-run
    $parser-&gt;namespace-&gt;dry_run; # The option's name is dry_run
    </pre> <p>A name or option strings are following by named parameters.</p> </li> <li>dest <p>The name of the attribute to be added to the namespace populated by <b>parse_args()</b>.</p> </li> <li>type =&gt; $type <p>Specify the type of the argument. It can be one of the following values:</p> </li>
</ul> <ul> <li>Scalar <p>The option takes a scalar value.</p> </li> <li>Array <p>The option takes a list of values. The option can appear multiple times in the command line. Each value is appended to the list. It's stored in an arrayref in the namespace.</p> </li> <li>Pair <p>The option takes a list of key-value pairs separated by the equal sign '='. It's stored in a hashref in the namespace.</p> </li> <li>Bool <p>The option does not take an argument. It's set to true if the option is present or false otherwise. A 'no_bool' option is also available, which is the negation of <b>bool()</b>.</p> <p>For example:</p>  <pre>    $parser-&gt;add_argument('--dry-run', type =&gt; 'Bool');
    $ns = $parser-&gt;parse_args(split(' ', '--dry-run'));
    print $ns-&gt;dry_run; # true
    print $ns-&gt;no_dry_run; # false
    </pre> </li> <li>Count <p>The option does not take an argument and its value will be incremented by 1 every time it appears on the command line.</p> </li>
</ul> 
<ul> <li>split <p>split should work with types 'Array' and 'Pair' only.</p> <p>split specifies a string by which to split the argument string e.g. if split =&gt; ',', a,b,c will be split into [ 'a', 'b', 'c' ].When split works with type 'Pair', the parser will split the argument string and then parse each of them as pairs.</p> </li> <li>choices or choices_i <p>choices specifies a list of the allowable values for the argument or a subroutine that validates input values.</p> <p>choices_i specifies a list of the allowable values for the argument, but case insenstive, and it doesn't allow one to use a subroutine for validation.</p> <p>Either choices or chioces_i can be present or completely omitted, but not both at the same time.</p> </li> <li>default <p>The value produced if the argument is absent from the command line.</p> <p>Only one value is allowed for scalar argument types: Scalar, Count, and Bool.</p> </li> <li>required <p>Whether or not the command-line option may be omitted (optionals only). This has no effect on types 'Bool' and 'Count'. An named option is marked by the question mark ? in the generated usage, e.g. <br/> --help, -h ? show this help message and exit</p> <p>This parameter is ignored for Bool and Count types for they will already have default values.</p> </li> <li>help <p>A brief description of what the argument does.</p> </li> <li>metavar <p>A name for the argument in usage messages.</p> </li> <li>reset <p>Set reset to override the existing definition of an option. This will clear the value in the namspace as well.</p> </li> <li>nargs - Positional option only <p>This only instructs how many arguments the parser consumes. The program still needs to specify the right type to achieve the desired result.</p> </li>
</ul> <ul> <li>n <p>1 if not specified</p> </li> <li>? <p>1 or 0</p> </li> <li>+ <p>1 or more</p> </li> <li>* <p>0 or many. This will consume the rest of arguments.</p> </li>
</ul> 
<p><i>parse_args</i></p>

<pre>  $namespace = $parser-&gt;parse_args(@command_line);
</pre>
<p>This object method accepts a list of arguments or @ARGV if unspecified, parses them for values, and stores the values in the namespace object.</p>
<p>A few things may be worth noting about <b>parse_args()</b>.</p>
<p>First, parsing for Named Arguments is done by Getopt::Long</p>
<p>Second, parsing for positional arguments takes place after that for named arguments. It will consume what's still left in the command line.</p>
<p>Finally, the Namespace object is accumulatively poplulated. If <b>parse_args()</b> is called multiple times to parse a number of command lines, the same namespace object is accumulatively populated. For Scalar and Bool options, this means the previous value will be overwrittend. For Pair and Array options, values will be appended. And for a Count option, it will add on top of the previous value.</p>
<p>In face, the program can choose to pass a already populated namespace when creating a parser object. This is to allow the program to pre-load values to a namespace from conf files before parsing the command line.</p>
<p>And finally, it does NOT display usage messages if the argument list is empty. This may be contrary to many other implementations of argument parsing.</p>
<p><i>argv</i></p>

<pre>  @argv = $parser-&gt;argv; # called after parse_args
</pre>
<p>Call this after <b>parse_args()</b> is invoked to get the unconsumed arguments. It's up to the application to decide what to do if there is a surplus of arguments.</p>
<p><i>The Namespace Object</i></p>
<p>The parsed values are stored in a namespace object. Any class with the following three methods:</p>

<pre>  * A constructor new()
  * set_attr(name =&gt; value)
  * get_attr(name)
</pre>
<p>can be used as the Namespace class.</p>
<p>The default one is Getopt::ArgParse::Namespace. It uses autoload to provide a readonly accessor method using dest names to access parsed values. However, this is not required for user-defined namespace. So within the implementation, $namespace-&gt;get_attr($dest) should always be used.</p> <h3>Subcommand Support</h3>
<p>Note only one level of subcommand parsing is supported. Subcommands cannot have subcommands.</p>
<p>Call <b>add_subparsers()</b> first to initialize the current parser for subcommand support. A help subcommand is created as part of the initialization. The help subcommand has the following options:</p>

<p>required positional arguments:
<br/> COMMAND ? Show the usage for this command optional named arguments:
<br/> --help, -h ? show this help message and exit
<br/> --all, -a ? Show the full usage</p>
<p>Call <b>add_parser()</b> to add a subparser for each subcommand. Use the parser object returned by <b>add_parser()</b> to add the options to the subcommand.</p>
<p>Once subcommand support is on, if the first argument is not a flag, i.e. starting with a dash '-', the parser's <b>parse_args()</b> will treat it as a subcommand. Otherwise, the parser parses for the defined arguments.</p>
<p>The namespace's <b>current_command()</b> will contain the subcommand after parsing successfully.</p>
<p>Unlike arguments, subparsers cannot be reset.</p>
<p><i>add_subparsers</i></p>

<pre>  $parser-&gt;add_subparsers(
    title       =&gt; 'Subcommands',
    description =&gt; 'description about providing subcommands',
  );
</pre>
<p>add_subparsers must be called to initialize subcommand support.</p>
<ul> <li>title <p>A title message to mark the beginning of subcommand usage in the usage message</p> </li> <li>description <p>A general description appearing about the title</p> </li>
</ul>
<p><i>add_parser</i></p>

<pre>  $subparser = $parser-&gt;add_parser(
     'list',
     aliases     =&gt; [qw(ls)],
     help        =&gt; 'short description',
     description =&gt; 'a long one',
     parents =&gt; [ $common_args ], # inherit common args from
                                  # $common_args
  );
</pre>
<ul> <li>$command <p>The first argument is the name of the new command.</p> </li> <li>help <p>A short description of the subcommand.</p> </li> <li>description <p>A long description of the subcommand.</p> </li> <li>aliases <p>An array reference containing a list of command aliases.</p> </li> <li>parents <p>An array reference containing a list of parsers whose specification will be copied by the new parser.</p> </li>
</ul> <h3>get_parser</h3>
<pre>   $subparser = $parser-&gt;get_parser('ls');
</pre>
<p>Return the parser for parsing the $alias command if exsist.</p> <h3>Copying Parsers</h3>
<p>A parser can copy argument specification or subcommand specifciation for existing parsers. A use case for this is that the program wants all subcommands to have a command set of arguments.</p>
<p><i>copy_args</i></p>

<pre>   $parser-&gt;copy_args($common_args_parser);
</pre>
<p>Copy argument specification from the $parent parser</p>
<p><i>copy_parsers</i></p>

<pre>   $parser-&gt;copy_parsers($common_args_parser);
</pre>
<p>Copy parser specification for subcommands from the $parent parser</p>
<p><i>copy</i></p>

<pre>   $parser-&gt;copy($common_args_parser);
</pre>
<p>Copy both arguments and subparsers.</p> <h3>Usage Messages and Related Methods</h3>
<p><i>format_usage</i></p>

<pre>  $usage = $parser-&gt;format_usage;
</pre>
<p>Return the formatted usage message for the whole program in an array reference.</p>
<p><i>print_usage</i></p>

<pre>   $parser-&gt;print_usage;
</pre>
<p>Print the usage message returned by <b>format_usage()</b>.</p>
<p><i>format_command_usage</i></p>

<pre>  $usage = $parser-&gt;format_command_usage($subcommand);
</pre>
<p>Return the formatted usage message for the command in an array reference.</p>
<p><i>print_command_usage</i></p>

<pre>  $parser-&gt;print_command_usage($subcommand);
</pre>
<p>Print the usage message returned by <b>format_command_usage()</b>. If $command is not given, it will first try to use $self-&gt;namespace-&gt;help_command, which will be present for the help subcommand, and then $self-&gt;namespace-&gt;current_command.</p>
<p><i></i></p> <h2>SEE ALSO</h2>
<p>Getopt::Long Python's argparse</p> <h2>AUTHOR</h2>
<p>Mytram &lt;mytram2@gmail.com&gt; (original author)</p> <h2>CONTRIBUTORS</h2>
<p>Robbin Bonthond (rbonthond@github) Adam Pfeiffer (apinco@github)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Mytram.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
