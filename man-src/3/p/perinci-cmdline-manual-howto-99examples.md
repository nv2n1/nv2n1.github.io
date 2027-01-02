---
title: "Perinci::CmdLine::Manual::HowTo::99Examples(3)"
name: "perinci-cmdline-manual-howto-99examples"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-cmdline-manual-howto-99examples/"
description: "Perinci::CmdLine::Manual::Examples – Collection of examples"
---

<p>Perinci::CmdLine::Manual::Examples – Collection of examples</p> <h2>VERSION</h2>
<p>This document describes version 2.000.2 of Perinci::CmdLine::Manual::Examples (from Perl distribution Perinci-CmdLine), released on 2026-03-30.</p> <h2>DESCRIPTION</h2>
<p>In the examples, Perinci::CmdLine::Any is used to show examples that are applicable to either Perinci::CmdLine::Classic or Perinci::CmdLine::Lite. For examples that are more appropriate or only applicable to specific implementation, the specific module will be used.</p>
<p>Perinci::CmdLine::Classic is hereby referred to as &quot;PC::Classic&quot;, while Perinci::CmdLine as &quot;PC::Lite&quot;.</p> <h2>BASICS</h2> <h3>Simplest application</h3>
<p>Since Perinci::CmdLine is function- and metadata-based, you need to create at least one function and add some metadata for it. And you'll need to return the result as an enveloped response. The simplest is something like:</p>

<pre> #!perl
 use strict;
 use warnings;
 use Perinci::CmdLine::Any;
 our %SPEC;
 $SPEC{hello} = {
     v =&gt; 1.1,
     summary =&gt; 'Say hello',
 };
 sub hello {
     [200, &quot;OK&quot;, &quot;Hello, world!&quot;];
 }
 Perinci::CmdLine::Any-&gt;new(url =&gt; '/main/hello')-&gt;run;
</pre>
<p>The &quot;url&quot; attribute specifies the location of the function in URL format (see Riap for more details on the syntax of URL). It is basically a fully-qualified function name, with &quot;::&quot; replaced with &quot;/&quot;. With this URL-based syntax, it is possible to use a remote and/or non-Perl function for the CLI application.</p>
<p>The hash in $SPEC{hello} is called a Rinci metadata. The keys are called properties. There are two properties: &quot;v&quot; (which is always required with the value of 1.1 to specify version) and &quot;summary&quot; (which is actually optional, to describe the function).</p>
<p>In this example, the function and its metadata is put inside the same script. You can of course put them in a separate Perl module, and use them with e.g. &quot;url =&gt; '/Your/Module/func'&quot;. It is also worth mentioning that if you use the Perinci::CmdLine framework, your functions can also be used directly by other Perl modules/code since they are just regular Perl functions.</p>
<p>The function returns a 3-element array containing HTTP-like status code, a status message, and the actual result.</p>
<p>If you save the above script as &quot;hello&quot; run it on the command-line:</p>

<pre> % ./hello
 Hello, world!
</pre>
<p>Yup, not very interesting. You get help message for free:</p>

<pre> % ./hello --help
 % ./hello -h
</pre>
<p>As well as some common options like &quot;--format&quot; to return the result in a different format:</p>

<pre> % ./hello --json
 [200,&quot;OK&quot;,&quot;Hello, world!&quot;]
 % ./hello --format perl; # only in PC::Classic, not available in PC::Lite
 [200, &quot;OK&quot;, &quot;Hello, world!&quot;]
</pre> <h2>FUNCTION ARGUMENTS AND COMMAND-LINE OPTIONS</h2> <h3>Basics</h3>
<p>Function arguments map to command-line options. Example:</p>

<pre> #!perl
 use strict;
 use warnings;
 use Perinci::CmdLine::Any;
 our %SPEC;
 $SPEC{hello} = {
     v =&gt; 1.1,
     summary =&gt; 'Say hello',
     args =&gt; {
         name =&gt; {
             summary =&gt; 'Name to say hello to',
         },
     },
 };
 sub hello {
     my %args = @_;
     [200, &quot;OK&quot;, &quot;Hello, $args{name}!&quot;];
 }
 Perinci::CmdLine::Any-&gt;new(url =&gt; '/main/hello')-&gt;run;
</pre>
<p>When you run this:</p>

<pre> % ./hello --name Jimmy
 Hello, Jimmy!
</pre>
<p>If you run &quot;./hello --help&quot;, the option is now mentioned as well in the help message.</p>
<p>Unknown arguments will result in an error:</p>

<pre> % ./hello --gender m
 ERROR 400: Unknown option '--gender'
</pre>
<p>To specify that an argument is required, add &quot;req&quot; property to the argument specification with a true value:</p>

<pre>     args =&gt; {
         name =&gt; {
             summary =&gt; 'Name to say hello to',
             req =&gt; 1,
         },
     },
</pre>
<p>So when you run the app:</p>

<pre> % ./hello
 ERROR 400: Missing required argument 'name'
</pre>
<p>To specify that an argument can also be specified via positional command-line <i>argument</i> instead of just command-line <i>option</i>, add &quot;pos&quot; property to the argument specification:</p>

<pre>     args =&gt; {
         name =&gt; {
             summary =&gt; 'Name to say hello to',
             req =&gt; 1,
             pos =&gt; 0,
         },
     },
</pre>
<p>So when you run the app you can specify:</p>

<pre> % ./hello --name Jimmy
 Hello, Jimmy!
</pre>
<p>as well as:</p>

<pre> % ./hello Jimmy
 Hello, Jimmy!
</pre>
<p>Extra arguments will also result in an error:</p>

<pre> % ./hello Jimmy Gideon
 ERROR 400: Extra argument 'Gideon'
</pre> <h3>Argument schema (and more on text output formats)</h3>
<p>Following up from the previous example, here's another example with more arguments. Also note that I use PC::Classic since PC::Lite doesn't do schema validation.</p>

<pre> #!perl
 use 5.010;
 use strict;
 use warnings;
 use Perinci::CmdLine;
 our %SPEC;
 $SPEC{hello} = {
     v =&gt; 1.1,
     summary =&gt; 'Say hello',
     args =&gt; {
         name =&gt; {
             summary =&gt; 'Name(s) to say hello to',
             schema  =&gt; [array =&gt; {of =&gt; 'str', min_len=&gt;1}],
             req     =&gt; 1,
             pos     =&gt; 0,
             slurpy  =&gt; 1,
         },
         gender =&gt; {
             summary =&gt; 'The gender of the name(s)',
             schema  =&gt; [str =&gt; {in =&gt; ['m','f']}],
         },
     },
 };
 sub hello {
     my %args = @_;
     my $g = $args{gender};
     my @res;
     for my $name (@{ $args{name} // [] }) {
         push @res, join(&quot;&quot;,
             &quot;Hello, &quot;,
             (!$g ? &quot;&quot; : $g eq 'm' ? &quot;Mr. &quot; : &quot;Mrs. &quot;),
             $name, '!',
         );
     }
     [200, &quot;OK&quot;, \@res];
 }
 Perinci::CmdLine-&gt;new(url =&gt; '/main/hello')-&gt;run;
</pre>
<p>If you run this program:</p>

<pre> % ./hello Jimmy Sion Habil
 % ./hello --name Jimmy --name Sion --name Habil
 Hello, Jimmy!
 Hello, Sion!
 Hello, Habil!
 % ./hello --name-json '[&quot;Jimmy&quot;,&quot;Sion&quot;,&quot;Habil&quot;]' --gender m
 Hello, Mr. Jimmy!
 Hello, Mr. Sion!
 Hello, Mr. Habil!
</pre>
<p>Some things you might notice. First, there is a &quot;schema&quot; property for each argument. &quot;name&quot; is specified as having a type of array of strings. To set this argument from the CLI, you can either specify multiple times (e.g. &quot;--name NAME1 --name NAME2 ...&quot;) or specify using JSON (i.e. &quot;--name-json JSONSTR&quot;).</p>
<p>Second, the &quot;name&quot; argument specifies the &quot;slurpy&quot; property. This is used in conjunction with the &quot;pos&quot; property. It declares that the argument will gobble up command-line arguments from &quot;pos&quot; to the end. So you can also specify the values of the &quot;name&quot; argument with &quot;ARG1 ARG2 ...&quot;.</p>
<p>Third, if you specify value that does not validate, an error will be produced.</p>

<pre> % ./hello --name-json '[]'
 ERROR 400: Invalid value for argument 'name': Length must be at least 1
 % ./hello --name Jimmy --name Sion --name Habil --gender x
 ERROR 400: Invalid value for argument 'gender': Must be one of [&quot;m&quot;,&quot;f&quot;]
</pre>
<p>See Data::Sah for more about the schema syntax.</p>
<p>Fourth, you return the result as a data structure (an array) instead of directly printing the result using print() or say(). This is done to make your function more reusable outside the context of CLI. PC::Classic will format your data structure nicely using Data::Format::Pretty. Your array will be printed as a multicolumn ANSI table by default, on interactive mode. If you pipe the output of your program, you will by default get a simpler text output. This can be chosen explicitly using the &quot;--format&quot; common option.</p>

<pre> % ./hello Jimmy Sion Habil --format text; # will output pretty or simple depending on whether interactive
 % ./hello Jimmy Sion Habil --format text-simple; # will still output simple table even when interactive
 % ./hello Jimmy Sion Habil --format text-pretty; # will still output pretty table even when piped
</pre> <h3>Short option aliases</h3>
<p>To add short options, you can use the &quot;cmdline_aliases&quot; property in the argument specification:</p>

<pre>         name =&gt; {
             ...
             cmdline_aliases =&gt; { n =&gt; {} },
         },
         gender =&gt; {
             ...
             cmdline_aliases =&gt; { g =&gt; {} },
         },
</pre>
<p>Now instead of:</p>

<pre> % ./hello --name Jimmy --name Sion --name Habil --gender m
</pre>
<p>you can also use:</p>

<pre> % ./hello -n Jimmy -n Sion -n Habil -g m
</pre> <h3>More on command-line option aliases</h3>
<p>You are not limited to one alias, or one letter:</p>

<pre>         gender =&gt; {
             ...
             cmdline_aliases =&gt; { g =&gt; {}, sex =&gt; {} },
         },
</pre>
<p>Now all these are equivalent:</p>

<pre> % ./hello ... --gender m
 % ./hello ... -g m
 % ./hello ... --sex m
</pre>
<p>Suppose you want to create an alias &quot;-m&quot; to mean &quot;--gender m&quot; and &quot;-f&quot; to mean &quot;--gender f&quot; instead:</p>

<pre>         gender =&gt; {
             ...
             cmdline_aliases =&gt; {
                 m =&gt; { schema=&gt;'bool', code =&gt; sub {my $args=shift; $args-&gt;{gender} = 'm' } },
                 f =&gt; { schema=&gt;'bool', code =&gt; sub {my $args=shift; $args-&gt;{gender} = 'f' } },
             },
         },
</pre>
<p>Now you can say:</p>

<pre> % ./hello Jimmy Sion -m
 Hello, Mr. Jimmy!
 Hello, Mr. Sion!
 % ./hello Nunung Misye -f
 Hello, Mrs. Nunung!
 Hello, Mrs. Misye!
</pre> <h3>My function has some cmdline_aliases or cmdline_src defined but I want to change it!</h3>
<p>For example, your &quot;f1&quot; function metadata might look like this:</p>

<pre> package Package::F1;
 our %SPEC;
 $SPEC{f1} = {
     v =&gt; 1.1,
     args =&gt; {
         foo =&gt; {
             cmdline_aliases =&gt; { f=&gt; {} },
         },
         bar =&gt; { ... },
         fee =&gt; { ... },
     },
 };
 sub f1 { ... }
 1;
</pre>
<p>And your command-line script &quot;f1&quot;:</p>

<pre> #!perl
 use Perinci::CmdLine;
 Perinci::CmdLine-&gt;new(url =&gt; '/Package/F1/f1')-&gt;run;
</pre>
<p>Now you want to create a command-line script interface for this function, but with &quot;-f&quot; as an alias for &quot;--fee&quot; instead of &quot;--foo&quot;. This is best done by modifying the metadata and creating a wrapper function to do this, e.g. your command-line script &quot;f1&quot; becomes:</p>

<pre> package main;
 use Perinci::CmdLine;
 use Package::F1;
 use Data::Clone;
 our %SPEC;
 $SPEC{f1} = clone $Package::F1::SPEC{f1};
 delete $SPEC{f1}{args}{foo}{cmdline_aliases};
 $SPEC{f1}{args}{fee}{cmdline_aliases} = {f=&gt;{}};
 *f1 = \&amp;Package::F1::f1;
 Perinci::CmdLine-&gt;new(url =&gt; '/main/f1')-&gt;run;
</pre>
<p>This also demonstrates the convenience of having the metadata as a data structure: you can manipulate it however you want. There is also a convenient helper function available in Perinci::Sub::Util when you want to create a modified subroutine based on another:</p>

<pre> package main;
 use Perinci::CmdLine;
 use Perinci::Sub::Util qw(gen_modified_sub);
 gen_modified_sub(
     output_name =&gt; 'f1',
     base_name   =&gt; 'Package::F1::f1',
     modify_args =&gt; {
         foo =&gt; sub { my $as = shift; delete $as-&gt;{cmdline_aliases}   },
         fee =&gt; sub { my $as = shift; $as-&gt;{cmdline_aliases} = {f=&gt;{} },
     },
 );
 Perinci::CmdLine-&gt;new(url =&gt; '/main/f1')-&gt;run;
</pre> <h3>Overriding common option</h3>
<p>Example: My function has argument named 'format', but it is blocked by common option '--format'!</p>
<p>To add/remove/rename common options, see the documentation on &quot;common_opts&quot; attribute. In this case, you want:</p>

<pre> delete $cmd-&gt;common_opts-&gt;{format};
 #delete $cmd-&gt;common_opts-&gt;{format_options}; # you might also want this
</pre>
<p>or perhaps rename it:</p>

<pre> $cmd-&gt;common_opts-&gt;{output_format} = $cmd-&gt;common_opts-&gt;{format};
 delete $cmd-&gt;common_opts-&gt;{format};
</pre> <h2>INPUT</h2> <h3>Accepting input from STDIN (or files)</h3>
<p>If you specify 'cmdline_src' to 'stdin' to a 'str' argument, the argument's value will be retrieved from standard input if not specified. Example:</p>

<pre> use Perinci::CmdLine;
 $SPEC{cmd} = {
     v =&gt; 1.1,
     args =&gt; {
         arg =&gt; {
             schema =&gt; 'str*',
             cmdline_src =&gt; 'stdin',
         },
     },
 };
 sub cmd {
     my %args = @_;
     [200, &quot;OK&quot;, &quot;arg is '$args{arg}'&quot;];
 }
 Perinci::CmdLine-&gt;new(url=&gt;'/main/cmd')-&gt;run;
</pre>
<p>When run from command line:</p>

<pre> % cat file.txt
 This is content of file.txt
 % cat file.txt | cmd
 arg is 'This is content of file.txt'
</pre>
<p>If your function argument is an array, array of lines will be provided to your function.</p>
<p>Note that this will glob the whole content of input into memory. If you want streaming, see the next section.</p> <h3>Accept streaming input</h3>
<p>To accept streaming input, you specify one or more of your arguments as &quot;stream=&gt;1&quot;. Also, these arguments need to specify their source either from file, STDIN, or STDIN/files, by setting &quot;cmdline_src =&gt; file|stdin|stdin_or_files&quot;, because otherwise, just receiving value from command-line option like &quot;--arg val&quot; is not very interesting :-). You will receive your function argument as a coderef which you can call repeatedly until input is exhausted (at the point of which the coderef will return undef).</p>

<pre> $SPEC{perl_wc} = {
     v =&gt; 1.1,
     args =&gt; {
         input =&gt; {
             schema =&gt; 'str*',
             stream =&gt; 1,
             cmdline_src =&gt; 'stdin_or_files',
         },
     },
 };
 sub perl_wc {
     my %args = @_;
     my $input = $args{input};
     my $chars = 0;
     my $words = 0;
     my $lines = 0;
     while (my $line = $input-&gt;()) {
         $lines++;
         $chars += length($line);
         chomp $line;
         my @w = split /[ \t]+/o, $line; $words += @w;
     }
     [200, &quot;OK&quot;, {chars=&gt;$chars, words=&gt;$words, lines=&gt;$lines}];
 }
</pre>
<p>When run:</p>

<pre> % ls -l | perl_wc
 +-------+-------+
 | key   | value |
 +-------+-------+
 | chars |  1995 |
 | lines |    42 |
 | words |    61 |
 +-------+-------+
</pre>
<p>Note: by default you will get string/text input line-by-line, and for binary (&quot;buf&quot;) per-64k. This will be configurable in the future.</p>
<p>If argument type is not simple (e.g. an array or hash), then JSON stream input will be assumed. This means, each line of input will be parsed as JSON.</p> <h2>OUTPUT</h2> <h3>Default output format</h3>
<p>TODO</p> <h3>Removing borders</h3>
<p>By default, the text format produces bordered tables in interactive mode, e.g. if you have this program:</p>

<pre> $SPEC{foo} = {v=&gt;1.1};
 sub foo {
     [200, &quot;OK&quot;, [[1,2], [3,4], [5,6]]];
 }
 use Perinci::CmdLine::Any;
 Perinci::CmdLine::Any-&gt;new(url =&gt; '/main/foo')-&gt;run;
</pre>
<p>and you run it, you will have:</p>

<pre> % foo
 +---+---+
 | 1 | 2 |
 | 3 | 4 |
 | 5 | 6 |
 +---+---+
</pre>
<p>and if you use &quot;--format text-simple&quot;, only then it will become a tab-separated format:</p>

<pre> % foo --format text-simple
 1       2
 3       4
 5       6
</pre>
<p>But if you don't like this formatting and want to default to simpler formatting by default, you can add &quot;cmdline.default_format&quot; attribute to your function metadata:</p>

<pre> $SPEC{foo} = {v=&gt;1.1, 'cmdline.default_format' =&gt; 'text-simple'};
</pre>
<p>Using this attribute, you can also default to JSON, and so on if you want.</p>
<p>You can also do this on a per-result basis, by adding &quot;cmdline.default_format&quot; attribute in your result metadata, e.g.:</p>

<pre> sub foo {
     [200, &quot;OK&quot;, [[1,2], [3,4], [5,6]], {'cmdline.default_format'=&gt;'text-simple'}];
 }
</pre> <h3>Streaming output</h3>
<p>To produce streaming output, set &quot;stream=&gt;1&quot; in &quot;result&quot; spec in function metadata. Then in your function, return a subroutine reference that will allow caller to read data from.</p>

<pre> $SPEC{nat} = {
     v =&gt; 1.1,
     summary =&gt; 'Generate an infinite sequence of natural numbers',
     args =&gt; {},
     result =&gt; {
         stream =&gt; 1,
         schema =&gt; 'str*',
     },
 };
 sub nat {
     my $n = 1;
     [200, &quot;OK&quot;, sub { $n++ }];
 }
</pre>
<p>If result type is not simple (e.g. an array or hash), then each record will be encoded into JSON, to produce JSON stream.</p>
<p>If you want to return a file content as a stream (instead of slurping the whole content into memory):</p>

<pre> $SPEC{catfile} = {
     v =&gt; 1.1,
     summary =&gt; &quot;Display file contents&quot;,
     args =&gt; { file =&gt; { schema =&gt; 'filename*', req=&gt;1, pos=&gt;0 } },
     result =&gt; { stream =&gt; 1, schema =&gt; 'str*' },
 };
 sub catfile {
     my %args = @_;
     my $file = $args{file};
     open my $fh, &quot;&lt;&quot;, $file or return [500, &quot;Can't open file '$file': $!&quot;];
     [200, &quot;OK&quot;, sub { scalar(&lt;$fh&gt;) }];
 }
</pre> <h3>Adding support for new format</h3>
<p>TODO</p> <h3>Pager</h3>
<p>TODO</p> <h3>Word wrapping</h3>
<p>If your table has long text that is better shown in a multi-line cell, you can do:</p>

<pre> % FORMAT_PRETTY_TABLE_BACKEND=Text::ANSITable your-app ...
</pre>
<p>to use Text::ANSITable, which by default wraps long text in table cells.</p> <h2>CONFIGURATION</h2> <h3>Basics</h3>
<p>In the function-centric world of Perinci::CmdLine, configuration is just another way to supply values to function arguments (before being potentially overridden by command-line arguments). Configuration files are written in IOD format, which is basically &quot;INI with extra features&quot;. By default, configuration files are searched in &quot;/etc&quot; and then your home directory, with the name of <i>program_name</i> + &quot;.conf&quot;. So if you have:</p>

<pre> # ~/prog.conf
 foo=1
 bar=2
</pre>
<p>and:</p>

<pre> # prog
 #!perl
 use Perinci::CmdLine::Any;
 $SPEC{prog} = {
     v =&gt; 1.1,
     args =&gt; {
         foo =&gt; {},
         bar =&gt; {},
     },
 };
 sub prog {
     my %args = @_;
     [200, &quot;OK&quot;, &quot;foo is $args{foo}, while bar is $args{bar}&quot;];
 }
 Perinci::CmdLine::Any-&gt;new(url=&gt;'/main/prog')-&gt;run;
</pre>
<p>When you run:</p>

<pre> % prog
</pre>
<p>you'll get:</p>

<pre> foo is 1, while bar is 2
</pre>
<p>Multiple configuration files will be merged, so if you have:</p>

<pre> # /etc/prog.conf
 foo=1
 bar=2
 # ~/prog.conf
 foo=10
</pre>
<p>you'll get:</p>

<pre> foo is 10, while bar is 2
</pre> <h3>Configuration profiles</h3>
<p>Configuration file can store more than one set of arguments, through specially named sections, called profiles:</p>

<pre> # ~/prog.conf
 foo=1
 bar=2
 [profile=p1]
 foo=21
 bar=22
 [profile=p2]
 foo=31
 bar=32
</pre>
<p>Running the program:</p>

<pre> % prog
 foo is 1, while bar is 2
 % prog --config-profile p1
 foo is 21, while bar is 22
 % prog --config-profile p2
 foo is 31, while bar is 32
</pre> <h3>Configuration with subcommands</h3>
<p>TODO</p> <h3>Ignoring configuration files</h3>
<p>If you don't want to use any configuration files, you can use:</p>

<pre> % prog --noconfig ...
</pre> <h3>DEBUGGING</h3>
<p>TODO</p> <h3>REMOTE FUNCTION</h3> <h2>SHELL COMPLETION</h2> <h3>Custom completion</h3>
<p>By default, Perinci::Sub::Complete's complete_arg_val() can employ some heuristics to complete argument values, e.g. from the &quot;in&quot; clause or &quot;max&quot; and &quot;min&quot;:</p>

<pre> $SPEC{set_ticket_status} = {
     v =&gt; 1.1,
     args =&gt; {
         ticket_id =&gt; { ... },
         status =&gt; {
             schema =&gt; ['str*', in =&gt; [qw/new open stalled resolved rejected/],
         },
     },
 }
</pre>
<p>But if you want to supply custom completion, the Rinci::function specification allows specifying a &quot;completion&quot; property for your argument, for example:</p>

<pre> use Complete::Util qw(complete_array_elem);
 $SPEC{del_user} = {
     v =&gt; 1.1,
     args =&gt; {
         username =&gt; {
             schema =&gt; 'str*',
             req =&gt; 1,
             pos =&gt; 0,
             completion =&gt; sub {
                 my %args = @_;
                 # get list of users from database or whatever
                 my @users = ...;
                 complete_array_elem(array=&gt;\@users, word=&gt;$args{word});
             },
         },
         ...
     },
 };
</pre>
<p>You can use completion in your command-line program:</p>

<pre> % del-user --username &lt;tab&gt;
 % del-user &lt;tab&gt; ; # since the 'username' argument has pos=0
</pre> <h3>My custom completion does not work, how do I debug it?</h3>
<p>Completion works by the shell invoking our (the same) program with &quot;COMP_LINE&quot; and &quot;COMP_POINT&quot; environment variables. You can do something like this to see debugging information:</p>

<pre> % COMP_LINE='myprog --arg x' COMP_POINT=13 PERL5OPT=-MLog::ger::App TRACE=1 myprog --arg x
</pre>
<p>You can also use the testcomp utility (included in the App::CompleteUtils distribution) to help debug your custom completion:</p>

<pre> % testcomp myprog --arg x^
</pre>
<p>Place the &quot;^&quot; caret character to simulate the position of the cursor when tab-completion is attempted.</p>  <h2>OTHERS</h2> <h3>Modifying common options</h3> <h3>Customizing help message</h3> <h3>Dealing with binary data</h3> <h3>(Client) (Server) Dealing with binary data</h3>
<p>The choice as JSON as the network transport protocol for Riap (because it is the lowest common denominator across languages like JavaScript, PHP, Python, Ruby, Perl) makes dealing with binary data requires an extra step or two. The Perinci::CmdLine framework are equipped with some features to make this simpler and more convenient.</p>
<p>First, to make a function that accepts binary data (in its arguments), you need to specify the argument type as &quot;buf&quot;. To return binary data as result, you need to specify &quot;result&quot;'s schema type as &quot;buf&quot;. Example:</p>

<pre> package MyLib;
 our %SPEC;
 $SPEC{gzip} = {
     v =&gt; 1.1,
     summary =&gt; 'Gzip some data',
     args =&gt; {
         data =&gt; {
             summary =&gt; 'Data to compress',
             schema =&gt; 'buf*',
             req =&gt; 1,
         },
     },
 };
 sub gzip {
     require IO::Compress::Gzip;
     my %args = @_;
     my $compressed;
     IO::Compress::Gzip::gzip($args{data} =&gt; $compressed)
         or return [500, &quot;Compression failed&quot;];
     [200, &quot;OK&quot;, $compressed];
 }
</pre>
<p>If you use this function in Perinci::CmdLine, you will get the command-line option &quot;--data-base64&quot; in addition to the usual &quot;--data&quot;. With &quot;--data-base64&quot;, you can specify binary data including NUL bytes from the command-line.</p>
<p>If you specify the argument as accepting data from stdin or files like this:</p>

<pre>     args =&gt; {
         data =&gt; {
             summary =&gt; 'Data to compress',
             schema =&gt; 'buf*',
             req =&gt; 1,
             cmdline_src =&gt; 'stdin_or_files',
         },
     },
</pre>
<p>you can pass binary data, e.g.:</p>

<pre> % yourprog &lt; /some/bindata
</pre>
<p>Perinci::CmdLine will take care of encoding this data to network server when you specify &quot;riap_version&quot; attribute to 1.2. So this process is transparent to you.</p>
<p>When outputting binary result, in the &quot;text&quot; output formats, Perinci::CmdLine will also print the binary result from server as-is without any newline added. So you can pipe binary data to files/processes unmodified.</p> <h2>SUBCOMMANDS</h2> <h3>Default subcommand</h3>
<p>A default subcommand can be defined. This subcommand is selected without user specifying it the first command-line argument. A real-world example of this is from File::Trash::Undoable. The <b>trash-u</b> command is by default selecting the &quot;trash&quot; subcommand:</p>

<pre> % trash-u file1 file2
</pre>
<p>is equivalent to:</p>

<pre> % trash-u --cmd trash file1 file2
</pre>
<p>To select another subcommand other than &quot;trash&quot;, an explicit option is needed:</p>

<pre> % trash-u --list-contents ; # select the list_contents subcommand
 % trash-u --cmd empty     ; # select the empty subcommand
</pre>
<p>This is done via something like:</p>

<pre> Perinci::CmdLine-&gt;new(
     subcommands =&gt; {
         trash =&gt; { url=&gt;... },
         empty =&gt; { url=&gt;... },
         list_contents =&gt; { url=&gt;... },
     },
     default_subcommand =&gt; 'trash',
 )-&gt;run;
</pre> <h3>Default subcommand (override via first command-line argument)</h3>
<p>There is also a choice to specify a default subcommand which is overrideable via first command-line argument. A real-world example of this is from App::GitUtils. If the <b>gu</b> command is specified without any argument:</p>

<pre> % gu
</pre>
<p>then it is equivalent to:</p>

<pre> % gu info
</pre>
<p>but user can specify other subcommands:</p>

<pre> % gu post-commit
</pre>
<p>This is accomplished by setting:</p>

<pre> Perinci::CmdLine::Any-&gt;new(
     subcommands =&gt; {
         info        =&gt; {...},
         run_hooks   =&gt; {...},
         post_commit =&gt; {...},
         ...
     },
     default_subcommand =&gt; 'info',
     get_subcommand_from_arg =&gt; 2,
 )-&gt;run;
</pre> <h3>Dynamic list of subcommands</h3>
<p>TODO</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-CmdLine&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-CmdLine&gt;.</p> <h2>SEE ALSO</h2>
<p>Perinci::CmdLine::Manual</p>
<p>Perinci::Examples</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Perinci-CmdLine&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
