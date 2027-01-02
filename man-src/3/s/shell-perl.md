---
title: "Shell::Perl(3)"
name: "shell-perl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shell-perl/"
description: "Shell::Perl – A read-eval-print loop in Perl"
---

<p>Shell::Perl – A read-eval-print loop in Perl</p> <h2>SYNOPSYS</h2>
<pre>    use Shell::Perl;
    Shell::Perl-&gt;run_with_args;
</pre> <h2>DESCRIPTION</h2>
<p>This is the implementation of a command-line interpreter for Perl. I wrote this because I was tired of using <b>irb</b> when needing a calculator with a real language within. Ah, that and because it was damn easy to write it.</p>
<p>This module is the heart of the <b>pirl</b> script provided with <b>Shell-Perl</b> distribution, along with this module.</p> <h3>EXAMPLE SESSION</h3>
<pre>    $ pirl
    Welcome to the Perl shell. Type ':help' for more information
    pirl @&gt; 1+1
    2
    pirl @&gt; use YAML qw(Load Dump);
    ()
    pirl @&gt; $data = Load(&quot;--- { a: 1, b: [ 1, 2, 3] }\n&quot;);
    { a =&gt; 1, b =&gt; [1, 2, 3] }
    pirl @&gt; $var = 'a 1 2 3'; $var =~ /(\w+) (\d+) (\d+)/
    (&quot;a&quot;, 1, 2)
    pirl @&gt; :q
</pre> <h3>COMMANDS</h3>
<p>Most of the time, the shell reads Perl statements, evaluates them and outputs the result.</p>
<p>There are a few commands (started by ':') that are handled by the shell itself.</p>
<dl> 
<dt>:h(elp)</dt> 
<dd>Handy for remembering what the shell commands are.</dd> 
<dt>:q(uit)</dt> 
<dd>Leave the shell. The Perl statement &quot;exit&quot; will work too. <p>SYNONYMS: :exit, :x</p> </dd> 
<dt>:set out (D|DD|DDS|Y|P)</dt> 
<dd>Changes the dumper for the expression results used before output. The current supported are:</dd>
</dl> <dl> 
<dt>D</dt> 
<dd>&quot;Data::Dump&quot;</dd> 
<dt>DD</dt> 
<dd>&quot;Data::Dumper&quot;, the good and old core module</dd> 
<dt>DDS</dt> 
<dd>&quot;Data::Dump::Streamer&quot;</dd> 
<dt>Y</dt> 
<dd>&quot;YAML&quot;</dd> 
<dt>P</dt> 
<dd>a plain dumper (&quot;$ans&quot; or &quot;@ans&quot;)</dd>
</dl> <p>When creating the shell, the dump format is searched among the available ones in the order &quot;D&quot;, &quot;DD&quot;, &quot;DDS&quot;, &quot;Y&quot; and &quot;P&quot;. That means Data::Dump is preferred and will be used if available/installed. Otherwise, Data::Dumper is tried, and so on.</p>
<p>Read more about dumpers at Shell::Perl::Dumper.</p> <dl> 
<dt>:set ctx (scalar|list|void|s|l|v|$|@|_)</dt> 
<dd>Changes the default context used to evaluate the entered expression. The default is 'list'. <p>Intuitively, 'scalar', 's' and '$' are synonyms, just like 'list', 'l', and '@' or 'void', 'v', '_'.</p> <p>There is a nice way to override the default context in a given expression. Just a '#' followed by one of 'scalar|list|void|s|l|v|$|@|_' at the end of the expression.</p>  <pre>    pirl @&gt; $var = 'a 1 2 3'; $var =~ /(\w+) (\d+) (\d+)/
    (&quot;a&quot;, 1, 2)
    pirl @&gt; $var = 'a 1 2 3'; $var =~ /(\w+) (\d+) (\d+)/ #scalar
    1
    </pre> </dd> 
<dt>:set perl_version</dt> 
<dd>Changes the perl version (and current feature bundle) used to evaluate each statement. Usage examples are:  <pre>    :set perl_version 5.008
    :set perl_version v5.10
    :set perl_version        # current perl version, $]
    </pre> <p>Default is to use the current perl version, which works like &quot;eval &quot;use $];&quot;&quot;.</p> <p>Set to an empty string, as in</p>  <pre>    :set perl_version ''
    </pre> <p>for the behavior of pirl 0.0023 or earlier.</p> </dd> 
<dt>:reset</dt> 
<dd>Resets the environment, erasing the symbols created at the current evaluation package. See the section &quot;ABOUT EVALUATION&quot;.</dd>
</dl> <h3>METHODS</h3>
<p>Remember this is an alpha version, so the API may change and that includes the methods documented here. So consider this section as implementation notes for a while.</p>
<p>In later versions, some of these information may be promoted to a public status. Others may be hidden or changed and even disappear without further notice.</p>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>    $sh = Shell::Version-&gt;new;
    </pre> <p>The constructor.</p> </dd> 
<dt><b>run_with_args</b></dt> 
<dd> <pre>    Shell::Perl-&gt;run_with_args;
    </pre> <p>Starts the read-eval-print loop after reading options from @ARGV. It is a class method.</p> <p>If an option <b>-v</b> or <b>--version</b> is provided, instead of starting the REPL, it prints the script identification and exits with 0.</p>  <pre>   $ pirl -v
   This is pirl, version 0.0017 (bin/pirl, using Shell::Perl 0.0017)
    </pre> </dd> 
<dt><b>run</b></dt> 
<dd> <pre>    $sh-&gt;run;
    </pre> <p>The same as &quot;run_with_args&quot; but with no code for interpreting command-line arguments. It is an instance method, so that &quot;Shell::Perl-&gt;run_with_args&quot; is kind of:</p>  <pre>    Shell::Perl-&gt;new-&gt;run;
    </pre> </dd> 
<dt><b>eval</b></dt> 
<dd> <pre>    $answer = $sh-&gt;eval($exp);
    @answer = $sh-&gt;eval($exp);
    </pre> <p>Evaluates the user input given in $exp as Perl code and returns the result. That is the 'eval' part of the read-eval-print loop.</p> </dd> 
<dt><b>print</b></dt> 
<dd> <pre>    $sh-&gt;print(@args);
    </pre> <p>Prints a list of args at the output stream currently used by the shell.</p> </dd> 
<dt><b>help</b></dt> 
<dd> <pre>    $sh-&gt;help;
    </pre> <p>Outputs the help as provided by the command &quot;:help&quot;.</p> </dd> 
<dt><b>reset</b></dt> 
<dd> <pre>    $sh-&gt;reset;
    </pre> <p>Does nothing by now, but it will.</p> </dd> 
<dt><b>dump_history</b></dt> 
<dd> <pre>    $sh-&gt;dump_history();
    $sh-&gt;dump_history($file);
    </pre> <p>Prints the readline history to &quot;STDOUT&quot; or the optional file. Used to implement experimental command &quot;:dump history&quot;.</p> <p>This is experimental code and should change in the future. More control should be added and integrated with other terminal features.</p> </dd> 
<dt><b>set_ctx</b></dt> 
<dd> <pre>    $sh-&gt;set_ctx($context);
    </pre> <p>Assigns to the current shell context. The argument must be one of &quot; ( 'scalar', 'list', 'void', 's', 'l', 'v', '$', '@', '_' ) &quot;.</p> </dd> 
<dt><b>set_package</b></dt> 
<dd> <pre>    $sh-&gt;set_package($package);
    </pre> <p>Changes current evaluation package. Doesn't change if the new package name is malformed.</p> </dd> 
<dt><b>set_perl_version</b></dt> 
<dd> <pre>    $sh-&gt;set_perl_version($version);
    </pre> <p>Changes perl version used to evaluate statements.</p> </dd> 
<dt><b>set_out</b></dt> 
<dd> <pre>    $sh-&gt;set_out($dumper);
    </pre> <p>Changes the current dumper used for printing the evaluation results. Actually must be one of &quot;D&quot; (for Data::Dump), &quot;DD&quot; (for Data::Dumper), &quot;DDS&quot; (for Data::Dump::Streamer), &quot;Y&quot; (for YAML) or &quot;P&quot; (for plain string interpolation).</p> </dd> 
<dt><b>prompt_title</b></dt> 
<dd> <pre>    $prompt = $sh-&gt;prompt_title;
    </pre> <p>Returns the current prompt which changes with executable name and context. For example, &quot;pirl @&gt;&quot;, &quot;pirl $&gt;&quot;, and &quot;pirl &gt;&quot;.</p> </dd> 
<dt><b>quit</b></dt> 
<dd> <pre>    $sh-&gt;quit;
    </pre> <p>This method is invoked when these commands and statements are parsed by the REPL:</p>  <pre>    :q
    :quit
    :x
    :exit
    quit
    exit
    </pre> <p>It runs the shutdown procedures for a smooth termination of the shell. For example, it saves the terminal history file.</p> </dd>
</dl> <h2>GORY DETAILS</h2> <h3>ABOUT EVALUATION</h3>
<p>When the statement read is evaluated, this is done at a different package, which is &quot;Shell::Perl::sandbox&quot; by default.</p>
<p>So:</p>

<pre>    $ perl -Mlib=lib bin/pirl
    Welcome to the Perl shell. Type ':help' for more information
    pirl @&gt; $a = 2;
    2
    pirl @&gt; :set out Y # output in YAML
    pirl @&gt; \%Shell::Perl::sandbox::
    ---
    BEGIN: !!perl/glob:
      PACKAGE: Shell::Perl::sandbox
      NAME: BEGIN
    a: !!perl/glob:
      PACKAGE: Shell::Perl::sandbox
      NAME: a
      SCALAR: 2
</pre>
<p>This package serves as an environment for the current shell session and :reset can wipe it away.</p>

<pre>    pirl @&gt; :reset
    pirl @&gt; \%Shell::Perl::sandbox::
    ---
    BEGIN: !!perl/glob:
      PACKAGE: Shell::Perl::sandbox
      NAME: BEGIN
</pre> <h2>TO DO</h2>
<p>There is a lot to do, as always. Some of the top priority tasks are:</p>
<ul> <li>Accept multiline statements;.</li> <li>Refactor the code to promote easy customization of features.</li>
</ul> <h2>BUGS</h2>
<p>It is a one-line evaluator by now.</p>
<p>I don't know what happens if you eval within an eval. I don't expect good things to come. (Lorn who prodded me about this will going to find it out and then I will tell you.)</p>
<p>There are some quirks with Term::Readline (at least on Windows).</p>
<p>There are more bugs. I am lazy to collect them all and list them now.</p>
<p>Please report bugs via Github &lt;https://github.com/aferreira/pirl/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>This project is hosted at Github:</p>

<pre>    https://github.com/aferreira/pirl
</pre>
<p>To know about interactive Perl interpreters, there are two FAQS contained in perlfaq3 which are good starting points. Those are</p>

<pre>    How can I use Perl interactively?
    http://perldoc.perl.org/perlfaq3.html#How-can-I-use-Perl-interactively%3f
    Is there a Perl shell?
    http://perldoc.perl.org/perlfaq3.html#How-can-I-use-Perl-interactively%3f
</pre>
<p>Also:</p>
<ul> <li>Devel::REPL</li> <li>Reply</li> <li>A comparison of various REPLs &lt;http://shadow.cat/blog/matt-s-trout/mstpan-17/&gt;</li>
</ul> <h2>AUTHORS</h2>
<p>Adriano R. Ferreira, &lt;ferreira@cpan.org&gt;</p>
<p>Caio Marcelo, &lt;cmarcelo@gmail.com&gt;</p>
<p>Ron Savage, &lt;ron@savage.net.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007–2017 by Adriano R. Ferreira</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
