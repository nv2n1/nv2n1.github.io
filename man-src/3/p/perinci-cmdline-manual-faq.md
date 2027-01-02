---
title: "Perinci::CmdLine::Manual::FAQ(3)"
name: "perinci-cmdline-manual-faq"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-cmdline-manual-faq/"
description: "Perinci::CmdLine::Manual::FAQ – FAQs"
---

<p>Perinci::CmdLine::Manual::FAQ – FAQs</p> <h2>VERSION</h2>
<p>This document describes version 2.000.2 of Perinci::CmdLine::Manual::FAQ (from Perl distribution Perinci-CmdLine), released on 2026-03-30.</p> <h2>NOMENCLATURE</h2>
<p>&quot;[PC::Classic]&quot; denotes that the answer applies to Perinci::CmdLine::Classic only and not Perinci::CmdLine::Lite. &quot;[PC::Lite]&quot; denotes that the answer is specific to Perinci::CmdLine::Lite. &quot;[PC::Any]&quot; denotes that the answer is specific to Perinci::CmdLine::Any.</p> <h2>GENERAL</h2> <h3>Why are there multiple frameworks/flavors for Perinci::CmdLine?</h3>
<p>There are currently 3 (three) flavors of the framework: Perinci::CmdLine::Classic, Perinci::CmdLine::Lite, and Perinci::CmdLine::Inline. Which one you should use depends on your needs, because sadly, there is no one-size-fits-all.</p>
<p><b>Perinci::CmdLine::Classic.</b> Perinci::CmdLine::Classic (hereby called PC:Classic) is the first flavor which I developed (and it used to be called just Perinci::CmdLine). It has the most complete features as well as the prettiest output, but as it grows in features, other things like startup overhead and dependencies also grow.</p>
<p><b>Perinci::CmdLine::Lite.</b> So another project is started, Perinci::CmdLine::Lite (hereby called PC::Lite) that focuses on keeping startup overhead low to avoid making tab completion delay noticeable. PC:Lite aims to make CLI scripts typically start below 0.05s, while PC:Classic-based scripts currently start in about 0.2-0.5s which causes a noticeable delay when doing tab completion. PC:Lite also tries to reduce the number of dependencies (from 100+ down to 30+ or so). Some PC:Classic features are still missing in PC:Lite (see next question).</p>
<p>PC:Lite stays more lightweight by avoiding the use of libraries that have large dependencies or add too much to startup overhead. This includes replacing Perinci::Access with Perinci::Access::Lite for metadata access and avoiding Text::ANSITable for formatting results.</p>
<p>Implementation-wise, the two share a lot of common code in the form of their base class, Perinci::CmdLine::Base. The interface is also 99% the same.</p>
<p>It is possible that in the future the two versions will merge.</p>
<p><b>Perinci::CmdLine::Inline.</b> There is another flavor called PC:Inline. The goal of this flavor is to make your CLI scripts depend on nothing but Perl and the core modules. (It is also possible to make PC:Classic- or PC:Lite-based CLI script to also be freestanding by techniques like fatpacking or datapacking, but the resulting packed script will be much larger.) It has the lowest number of dependencies and the fastest startup overhead (around 0.01s). But currently it also has the least features.</p>
<p>It reduces startup overhead further by skipping the Riap layer and prefetching the Rinci metadata, precomputing the command-line options, and embedding all these in the scripts.</p>
<p>See Perinci::CmdLine::Inline for more details of the features it currently supports. This flavor is suitable for simple CLI scripts that need to be as lean and fast as possible, for example: hr (in App::hr) or gen-uuids (in App::UuidUtils).</p>
<p>All the flavors share the basic concept: running your Rinci-described functions on the command-line.</p>
<p>So which one should you choose? PC:Lite is the sane default choice, unless you need features that are currently not supported by PC:Lite, in which case you can consider using PC:Classic. If you really need fast startup, you can opt for PC:Inline. But note that when the backend function's Rinci metadata changes, you will need to rebuild the script because the metadata is embedded in the script (while in PC:Lite and PC:Classic, the script simply request the Rinci metadata during runtime).</p> <h3>What Classic features are currently still missing in Lite?</h3>
<ul> <li>More sophisticated formatting <p>Instead of Perinci::Result::Format (especially for 'text*' formats which use Data::Format::Pretty::Console and Text::ANSITable), to keep dependencies minimal and formatting quick, PC::Lite uses the following simple rules that work for a significant portion of common data structures:</p> <p>1) if result is undef, print nothing.</p> <p>2) if result is scalar, print it (with newline automatically added).</p> <p>3) if result is an array of scalars (check at most 5 first rows), print it one line for each element.</p> <p>4) if result is a hash of scalars (check at most 5 keys), print a two column table, first column is key and second column is value. Keys will be sorted.</p> <p>5) if result is an array of hashes of scalars (check at most 5 elements), print as table.</p> <p>6) if result is an array of arrays of scalars (check at most 5 elements), print as table.</p> <p>7) otherwise print as JSON (after cleaning it with Data::Clean::JSON).</p> <p>YAML and the other formats are not supported.</p> <p>Table is printed using the more lightweight and much faster Text::Table::Tiny.</p> <p>PC::Classic supports more sophisticated formatting, can keep colored and full-width Unicode characters stay aligned in a table.</p> </li> <li>Support for extra protocols <p>Instead of Perinci::Access, PC::Lite uses the more lightweight alternative Perinci::Access::Lite which does not support some URL schemes (riap+tcp, riap+unix, riap+pipe). http/https and local are supported though.</p> </li> <li>Extra stuffs that Perinci::Sub::Wrapper adds <p>PC::Classic uses function wrapper to automatically adds argument validation, dependency checking, and so on. However, this adds too much overhead so PC:Lite avoids it and do some of the stuffs by itself to avoid the overhead.</p> <p>PC:Lite does argument validation, as well as dependency checking. But there are other stuffs that Perinci::Sub::Wrapper adds that are not available, including: result validation, validation of input stream (streaming argument) as well as output stream (streaming result).</p> </li> <li>Color themes</li> <li>Undo</li> <li>I18N</li> <li>The following environment variables  <pre> PERINCI_CMDLINE_COLOR_THEME
 PERINCI_CMDLINE_SERVER
 COLOR
 UTF8
    </pre> </li>
</ul> <h3>What is Perinci::CmdLine::Any then?</h3>
<p>This is a module that allows you to select PC::Classic or PC::Lite. So your scripts do not need to be modified when user wants to switch between the two.</p> <h3>How does Perinci::CmdLine compare with other CLI-app frameworks?</h3>
<p>The main difference is that Perinci::CmdLine accesses your code through Riap protocol, not directly. This means that aside from local Perl code, Perinci::CmdLine can also provide CLI for code in remote hosts/languages. For a very rough demo, download and run this PHP Riap::TCP server https://github.com/sharyanto/php-Phinci/blob/master/demo/phi-tcpserve-terbilang.php on your system. After that, try running:</p>

<pre> % peri-run riap+tcp://localhost:9090/terbilang --help
 % peri-run riap+tcp://localhost:9090/terbilang 1234
</pre>
<p>Everything from help message, calling, argument checking, tab completion works for remote code as well as local Perl code.</p> <h3>But my application is OO? But I want an OO framework?</h3>
<p>This framework is currently function-centric. There are already several OO-based command-line frameworks on CPAN.</p> <h2>GENERATING DOCUMENTATION</h2> <h3>How do I add examples using Rinci metadata?</h3>
<p>In your Rinci function metadata, add the &quot;examples&quot; property, e.g.:</p>

<pre> # myapp script
 use Perinci::CmdLine::Any;
 our %SPEC;
 $SPEC{myadd} = {
     v =&gt; 1.1,
     args =&gt; {
         num1 =&gt; {summary=&gt;'First number' , schema='float*', req=&gt;1, pos=&gt;0},
         num2 =&gt; {summary=&gt;'Second number', schema='float*', req=&gt;1, pos=&gt;1},
         round =&gt; {
             summary=&gt;'Round to nearest integer',
             schema =&gt;'bool*',
             cmdline_aliases=&gt;{r=&gt;{}},
         },
     },
     examples =&gt; [
         {
             summary =&gt; 'Add two integers',
             args =&gt; {num1=&gt;7, num2=&gt;5},
         },
         {
             summary =&gt; 'Add two floats, round to nearest integer',
             args =&gt; {num1=&gt;7.1, num2=&gt;5.5, round=&gt;1},
             result =&gt; 13,
         },
     ],
 }
 sub myadd { ... }
 Perinci::CmdLine::Any-&gt;new(url =&gt; '/main/myadd')-&gt;run;
</pre>
<p>If you run &quot;myapp --help&quot;, you'll see the examples shown as:</p>

<pre> Examples:
   Add two integers:
   % myadd 7 5
   Add two floats, round to the nearest integer:
   % myadd 7.1 5.5 --round
</pre>
<p>If you use Dist::Zilla and Pod::Weaver and Pod::Weaver::Plugin::Rinci to generate your POD, you'll also have the Synopsis section filled with the above.</p> <h2>DEBUGGING</h2> <h3>How do I enable/view log messages?</h3>
<p>The framework produces log messages using Log::ger. You can display them on the screen, e.g. using Log::ger::App like:</p>

<pre> % TRACE=1 perl -MLog::ger::App /path/to/yourscript.pl
</pre>
<p>or:</p>

<pre> % TRACE=1 PERL5OPT=-MLog::ger::App yourscript.pl
</pre> <h3>How do I debug my CLI script?</h3>
<p>To see stack trace on error, you can use Devel::Confess. Perinci::CmdLine::Base detects if Devel::Confess is loaded and will return the stack trace for you:</p>

<pre> % perl -d:Confess /path/to/yourscript.pl
</pre>
<p>or:</p>

<pre> % PERL5OPT='-d:Confess' yourscript.pl
</pre> <h2>PROGRESS INDICATOR</h2> <h3>How do I show progress indicator?</h3>
<p>Perinci::CmdLine can work together with the Progress::Any framework. Either you setup progress output module manually:</p>

<pre> use Perinci::CmdLine::Any;
 use Progress::Any '$progress';
 use Progress::Any::Output 'TermProgressBarColor';
 $SPEC{app} = {
     v =&gt; 1.1,
     ...
 };
 sub app {
     $progress-&gt;target(5);
     for (1..5) {
         $progress-&gt;update(message =&gt; &quot;Item $_&quot;);
         sleep 1;
     }
     [200];
 }
 Perinci::CmdLine::Any-&gt;new(url =&gt; &quot;/main/app&quot;)-&gt;run;
</pre>
<p>or you can set &quot;progress&quot; feature in your function metadata, in which case Perinci::CmdLine::Lite will setup Progress::Any::Output::TermProgressBarColor for you automatically:</p>

<pre> use Perinci::CmdLine::Any;
 use Progress::Any '$progress';
 $SPEC{app} = {
     v =&gt; 1.1,
     ...
     features =&gt; { progress=&gt;1 },
 };
 sub app {
     $progress-&gt;target(5);
     for (1..5) {
         $progress-&gt;update(message =&gt; &quot;Item $_&quot;);
         sleep 1;
     }
     [200];
 }
 Perinci::CmdLine::Any-&gt;new(url =&gt; &quot;/main/app&quot;)-&gt;run;
</pre>
<p>The former way gives you flexibility to choose/customize your progress output module.</p> <h2>TODO</h2>
<p>Migrate to the Divio information structure. Some FAQ items belong in the Explanation category, some in How-To Guide category, ...</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-CmdLine&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-CmdLine&gt;.</p> <h2>SEE ALSO</h2>
<p>Perinci::CmdLine::Manual</p>
<p>For the Generating Documentation section: Rinci::function, Rinci::FAQ (the Documentation section)</p> <h2>AUTHOR</h2>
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
