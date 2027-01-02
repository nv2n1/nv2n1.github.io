---
title: "Perinci::CmdLine::Manual(3)"
name: "perinci-cmdline-manual"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-cmdline-manual/"
description: "Perinci::CmdLine::Manual – Perinci::CmdLine manual"
---

<p>Perinci::CmdLine::Manual – Perinci::CmdLine manual</p> <h2>VERSION</h2>
<p>This document describes version 2.000.2 of Perinci::CmdLine::Manual (from Perl distribution Perinci-CmdLine), released on 2026-03-30.</p> <h2>DESCRIPTION</h2> <h3>List Of Documents Included In This Distribution</h3>
<p>This is the list of PODs included in this distribution:</p>
<ul> <li>Perinci::CmdLine::Manual</li> <li>Perinci::CmdLine::Manual::Explanation::ArgumentValidation</li> <li>Perinci::CmdLine::Manual::FAQ</li> <li>Perinci::CmdLine::Manual::HowTo::99Examples</li> <li>Perinci::CmdLine::Manual::HowTo::Completion</li> <li>Perinci::CmdLine::Manual::HowTo::Debugging</li>
</ul> <h3>About This Manual</h3>
<p>This manual is organized using the documentation structure described in [1], where each documentation is categorized into one of four types:</p>

<pre>                                               |
                    TUTORIAL                   |               HOW-TO GUIDE
                                               |
     - learning-oriented                       |  - problem-oriented
     - goal: allow newcomer to get started     |  - goal: show how to solve specific problem
     - form: lessons                           |  - form: a series of steps
     - analogy: teaching a child to cook       |  - analogy: a recipe in a cookery book
                                               |
 ------(Most useful when we're studying)-------+-------(Most useful when we're working)------
                                               |
                   EXPLANATION                 |               REFERENCE
                                               |
     - understanding-oriented                  |  - information-oriented
     - goal: explain                           |  - goal: describe the machinery
     - form: discursive explanation            |  - form: dry description
     - analogy: article on culinary social     |  - analogy: a reference encyclopedia
       history                                 |    article
</pre>
<p>[1] https://docs.divio.com/documentation-system/</p>
<p>However, a lot of existing documentation are still not migrated to the above system.</p> <h3>About Perinci::CmdLine</h3>
<p>Perinci::CmdLine is a command-line application framework. It parses command-line options and dispatches to one of your specified Perl functions, passing the command-line options and arguments to the function. It accesses functions via Riap protocol (using the Perinci::Access Riap client library) so you can use remote functions transparently. Features:</p>
<ul> <li>Command-line options parsing <p>Non-scalar arguments (array, hash, other nested) can also be passed as JSON or YAML. For example, if the &quot;tags&quot; argument is defined as 'array', then all of below are equivalent:</p>  <pre> % mycmd --tags-yaml '[foo, bar, baz]'
 % mycmd --tags-json '[&quot;foo&quot;,&quot;bar&quot;,&quot;baz&quot;]'
 % mycmd --tags foo --tags bar --tags baz
    </pre> </li> <li>Help message (utilizing information from metadata, supports translation)  <pre> % mycmd --help
 % mycmd -h
 % mycmd -?
    </pre> </li> <li>Tab completion for various shells (including completion from remote code) <p>Example for bash:</p>  <pre> % complete -C mycmd mycmd
 % mycmd --he&lt;tab&gt; ; # --help
 % mycmd s&lt;tab&gt;    ; # sub1, sub2, sub3 (if those are the specified subcommands)
 % mycmd sub1 -&lt;tab&gt; ; # list the options available for sub1 subcommand
    </pre> </li> <li>Undo/redo/history <p>If the function supports transaction (see Rinci::Transaction, Riap::Transaction) the framework will setup transaction and provide command to do undo (--undo) and redo (--redo) as well as seeing the undo/transaction list (--history) and clearing the list (--clear-history).</p> </li> <li>Version (--version, -v)</li> <li>List available subcommands (--subcommands)</li> <li>Configurable output format (--format, --format-options) <p>By default &quot;yaml&quot;, &quot;json&quot;, &quot;text&quot;, &quot;text-simple&quot;, &quot;text-pretty&quot; are recognized.</p> </li>
</ul> <h3>Concepts</h3>
<p>Perinci::CmdLine is very function-oriented (and not object-oriented, on purpose). You write your &quot;business logic&quot; in a function (of course, you are free to subdivide or delegate to other functions, but there must be one main function for a single-subcommand CLI application, or one function for each subcommand in a multiple-subcommand CLI application.</p>

<pre> sub cliapp {
     ...
 }
</pre>
<p>You annotate the function with Rinci metadata, where you describe what arguments (and command-line aliases, if any) the function (program) accepts, the summary and description of those arguments, and several other aspects as necessary.</p>

<pre> $SPEC{cliapp} = {
     v =&gt; 1.1,
     summary =&gt; 'A program to do blah blah',
     args =&gt; {
         foo =&gt; {
             summary =&gt; 'foo argument',
             req =&gt; 1,
             pos =&gt; 0,
             cmdline_aliases =&gt; {f=&gt;{}},
         },
         bar =&gt; { ... },
     },
 };
 sub cliapp {
     ...
 }
</pre>
<p>Finally, you &quot;run&quot; your function:</p>

<pre> use Perinci::CmdLine::Any;
 Perinci::CmdLine::Any-&gt;new(url =&gt; '/main/cliapp')-&gt;run;
</pre>
<p>For a multi-subcommand application:</p>

<pre> Perinci::CmdLine::Any-&gt;new(
     url =&gt; '/main/cliapp',
     subcommands =&gt; {
         sc1 =&gt; { url =&gt; '/main/do_sc1' },
         sc2 =&gt; { url =&gt; '/main/do_sc2' },
         ...
     },
 )-&gt;run;
</pre>
<p>That's it. Command-line option parsing, help message, as well as tab completion will work without extra effort.</p>
<p>To run a remote function, you can simply specify a remote URL, e.g. &quot;http://example.com/api/somefunc&quot;. All the features like options parsing, help/usage, as well as tab completion will work with remote functions as well.</p> <h3>Logging</h3>
<p>Logging is done with Log::ger (for producing). For displaying logs, Log::ger::App is used.</p>
<p>Initializing logging adds a bit to startup overhead time, so the framework defaults to no logging. To turn on logging from the code, set the &quot;log&quot; attribute to true when constructing Perinci::CmdLine object. Or, use something like:</p>

<pre> % PERL5OPT=-MLog::ger::App TRACE=1 yourcli.pl
</pre> <h3>Configuration File</h3>
<p>Configuration files are read to preset the value of arguments, before potentially overridden/merged with command-line options. Configuration files are in IOD format, which is basically &quot;INI&quot; with some extra features.</p>
<p>By default, configuration files are searched in home directory then &quot;/etc&quot;, with the name of <i>program_name</i> + &quot;.conf&quot;. If multiple files are found, the contents are merged together.</p>
<p>If user wants to use a custom configuration file, she can issue &quot;--config-path&quot; command-line option.</p>
<p>If user does not want to read configuration file, she can issue &quot;--no-config&quot; command-line option.</p>
<p>INI files have the concept of &quot;sections&quot;. In Perinci::CmdLine, you can use sections to put settings that will only be applied to a certain subcommand, or a certain &quot;profile&quot;, or other conditions. &quot;Config profiles&quot; is a way to specify multiple sets/cases/scenarios in a single configuration file.</p>
<p>Example 1 (without any profile or subcommand):</p>

<pre> ; prog.conf
 foo=1
 bar=2
</pre>
<p>When executing program (the comments will show what arguments are set):</p>

<pre> % prog; # {foo=&gt;1, bar=&gt;2}
 % prog --foo 10; # {foo=&gt;10, bar=&gt;2}
</pre>
<p>Example 2 (with profiles):</p>

<pre> ; prog.conf
 [profile=profile1]
 foo=1
 bar=2
 [profile=profile2]
 foo=10
 bar=20
</pre>
<p>When executing program:</p>

<pre> % prog; # {}
 % prog --config-profile profile1; # {foo=&gt;1, bar=&gt;2}
 % prog --config-profile profile2; # {foo=&gt;10, bar=&gt;20}
</pre>
<p>Example 3 (with subcommands):</p>

<pre> ; prog.conf
 [subcommand=sc1]
 foo=1
 bar=2
 [subcommand=sc2]
 baz=3
 qux=4
</pre>
<p>When executing program:</p>

<pre> % prog sc1; # {foo=&gt;1, bar=&gt;2}
 % prog sc2; # {baz=&gt;3, qux=&gt;4}
</pre>
<p>Example 4 (with subcommands and profiles):</p>

<pre> ; prog.conf
 [subcommand=sc1 profile=profile1]
 foo=1
 bar=2
 [profile=profile2 subcommand=sc1]
 foo=10
 bar=20
</pre>
<p>When executing program:</p>

<pre> % prog sc1 --config-profile profile1; # {foo=&gt;1, bar=&gt;2}
 % prog sc1 --config-profile profile2; # {foo=&gt;10, bar=&gt;20}
</pre> <h3>Command-line Option/Argument Parsing</h3>
<p>This section describes how Perinci::CmdLine parses command-line options/arguments into function arguments. Command-line option parsing is implemented by Perinci::Sub::GetArgs::Argv.</p>
<p>For boolean function arguments, use &quot;--arg&quot; to set &quot;arg&quot; to true (1), and &quot;--noarg&quot; to set &quot;arg&quot; to false (0). A flag argument (&quot;[bool =&gt; {is=&gt;1}]&quot;) only recognizes &quot;--arg&quot; and not &quot;--noarg&quot;. For single letter arguments, only &quot;-X&quot; is recognized, not &quot;--X&quot; nor &quot;--noX&quot;.</p>
<p>For string and number function arguments, use &quot;--arg VALUE&quot; or &quot;--arg=VALUE&quot; (or &quot;-X VALUE&quot; for single letter arguments) to set argument value. Other scalar arguments use the same way, except that some parsing will be done (e.g. for date type, --arg 1343920342 or --arg '2012-07-31' can be used to set a date value, which will be a DateTime object.) (Note that date parsing will be done by Data::Sah and currently not implemented yet.)</p>
<p>For arguments with type array of scalar, a series of &quot;--arg VALUE&quot; is accepted, a la Getopt::Long:</p>

<pre> --tags tag1 --tags tag2 ; # will result in tags =&gt; ['tag1', 'tag2']
</pre>
<p>For other non-scalar arguments, also use &quot;--arg VALUE&quot; or &quot;--arg=VALUE&quot;, but VALUE will be attempted to be parsed using JSON, and then YAML. This is convenient for common cases:</p>

<pre> --aoa  '[[1],[2],[3]]'  # parsed as JSON
 --hash '{a: 1, b: 2}'   # parsed as YAML
</pre>
<p>For explicit JSON parsing, all arguments can also be set via --ARG-json. This can be used to input undefined value in scalars, or setting array value without using repetitive &quot;--arg VALUE&quot;:</p>

<pre> --str-json 'null'    # set undef value
 --ary-json '[1,2,3]' # set array value without doing --ary 1 --ary 2 --ary 3
 --ary-json '[]'      # set empty array value
</pre>
<p>Likewise for explicit YAML parsing:</p>

<pre> --str-yaml '~'       # set undef value
 --ary-yaml '[a, b]'  # set array value without doing --ary a --ary b
 --ary-yaml '[]'      # set empty array value
</pre>
<p><b>Submetadata</b>. Arguments from submetadata will also be given respective command-line options (and aliases) with prefixed names. For example this function metadata:</p>

<pre> {
     v =&gt; 1.1,
     args =&gt; {
         foo =&gt; {schema=&gt;'str*'},
         bar =&gt; {
             schema =&gt; 'hash*',
             meta =&gt; {
                 v =&gt; 1.1,
                 args =&gt; {
                     baz =&gt; {schema=&gt;'str*'},
                     qux =&gt; {
                         schema=&gt;'str*,
                     },
                 },
             },
         },
         quux =&gt; {
             schema =&gt; 'array*',
             element_meta =&gt; {
                 v =&gt; 1.1,
                 args =&gt; {
                     corge =&gt; {schema=&gt;'str*', cmdline_aliases=&gt;{C=&gt;{}},
                     grault =&gt; {schema=&gt;'str*'},
                 },
             },
         },
     },
 }
</pre>
<p>You can specify on the command-line:</p>

<pre> % prog --foo val \
     --bar-baz val --bar-qux val \
     --quux-corge 11 \
     --quux-corge 21 --quux-grault 22 \
     --quux-C 31
</pre>
<p>The resulting argument will be:</p>

<pre> {
     foo =&gt; 'val',
     bar =&gt; {
         baz =&gt; 'val',
         qux =&gt; 'val',
     },
     quux =&gt; [
         {corge=&gt;11},
         {corge=&gt;21, grault=&gt;22},
         {corge=&gt;31},
     ],
 }
</pre>
<p>For more examples on argument submetadata, see Perinci::Examples::SubMeta.</p> <h3>Shell Completion</h3>
<p>The framework can detect when &quot;COMP_LINE&quot; and &quot;COMP_POINT&quot; environment variables (set by bash when completing using external command) are set and then answer the completion. In bash, activating tab completion for your script is as easy as (assuming your script is already in PATH):</p>

<pre> % complete -C yourscript yourscript
</pre>
<p>That is, your script can complete itself (but scripts generated with Perinci::CmdLine::Inline are equipped with companion scripts for completion). The above command can be put in <i>~/.bashrc</i>. But it is recommended that you use shcompgen instead (see below).</p>
<p>Tcsh uses &quot;COMMAND_LINE&quot; instead. The framework can also detect that.</p>
<p>For other shells: some shells can emulate bash (like zsh) and for some other (like fish) you need to generate a set of &quot;complete&quot; commands for each command-line option.</p>
<p>&quot;shcompgen&quot; is a CLI tool that can detect all scripts in PATH if they are using Perinci::CmdLine (as well as a few other frameworks) and generate shell completion scripts for them. It supports several shells. Combined with cpanm-shcompgen, you can install modules and have the shell completion of scripts activated immediately.</p> <h3>Progress Indicator</h3>
<p>For functions that express that they do progress updating (by setting their &quot;progress&quot; feature to true), Perinci::CmdLine will setup an output, currently either Progress::Any::Output::TermProgressBar if program runs interactively.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-CmdLine&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-CmdLine&gt;.</p> <h2>SEE ALSO</h2>
<p>A list of tutorial posts on my blog, will eventually be moved to POD: &lt;https://perlancar.wordpress.com/category/pericmd-tut/&gt;</p> <h2>AUTHOR</h2>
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
