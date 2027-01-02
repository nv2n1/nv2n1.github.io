---
title: "Progress::Any(3)"
name: "progress-any"
section: "3"
letter: "p"
url: "/docs/linux/man/3-progress-any/"
description: "Progress::Any – Record progress to any output"
---

<p>Progress::Any – Record progress to any output</p> <h2>VERSION</h2>
<p>This document describes version 0.220 of Progress::Any (from Perl distribution Progress-Any), released on 2022-10-18.</p> <h2>SYNOPSIS</h2>
<p>Example of using in a script with terminal progress bar as output (progress bar will be cleared on "finish()") (you'll need to install Progress::Any::Output::TermProgressBarColor as well):</p><pre><code> use Progress::Any '$progress';
 use Progress::Any::Output 'TermProgressBarColor';
 $progress-&gt;target(10);
 for (1..10) {
     $progress-&gt;update(message =&gt; "Doing item $_");
     sleep 1;
 }
 $progress-&gt;finish();</code></pre><p>Sample output:</p><pre><code> % ./script.pl
  60% [Doing item 6====           ]3s left</code></pre><p>Another example, this time with terminal message as output:</p><pre><code> use Progress::Any '$progress';
 use Progress::Any::Output 'TermMessage', template =&gt; '[%n] %P/%T (%6.2p%%) %m';
 $progress-&gt;target(10);
 for (1..10) {
     $progress-&gt;update(message =&gt; "Item $_/10");
     sleep 1;
 }
 sleep 1;
 $progress-&gt;finish(message =&gt; "Finished!");</code></pre><p>Sample output:</p><pre><code> % ./script.pl
 [] 1/10 ( 10.00%) Item 1/10
 [] 2/10 ( 20.00%) Item 2/10
 ...
 [] 10/10 (100.00%) Item 10/10
 [] 10/10 (100.00%) Finished!</code></pre><p>Example of using in a module as well as script:</p><pre><code> # in lib/MyApp.pm
 package MyApp;
 use Progress::Any;
 sub download {
     my @urls = @_;
     return unless @urls;
     my $progress = Progress::Any-&gt;get_indicator(
         task =&gt; "download", pos=&gt;0, target=&gt;scalar @urls);
     for my $url (@urls) {
         # download the $url ...
         $progress-&gt;update(message =&gt; "Downloaded $url");
     }
     $progress-&gt;finish;
 }
 # in script.pl
 use MyApp;
 use Progress::Any::Output;
 Progress::Any::Output-&gt;set('TermProgressBarColor');
 MyApp::download("url1", "url2", "url3", "url4", "url5");</code></pre><p>Sample output:</p><pre><code> % ./script.pl
  20% [====== Downloaded url1           ]0m00s Left</code></pre><p>Example that demonstrates multiple indicator objects:</p><pre><code> use Progress::Any;
 use Progress::Any::Output;
 my $pdl = Progress::Any-&gt;get_indicator(task =&gt; 'download');
 Progress::Any::Output-&gt;set({task=&gt;'download'}, 'TermMessage', template =&gt; '[%-8t] [%P/%2T] %m');
 my $pcp = Progress::Any-&gt;get_indicator(task =&gt; 'copy');
 Progress::Any::Output-&gt;set({task=&gt;'copy'    }, 'TermMessage', template =&gt; '[%-8t] [%P/%2T] %m');
 $pdl-&gt;target(10);
 $pdl-&gt;update(message =&gt; "downloading A");
 $pcp-&gt;update(message =&gt; "copying A");
 sleep 1;
 $pdl-&gt;update(message =&gt; "downloading B");
 $pcp-&gt;update(message =&gt; "copying B");</code></pre><p>will show something like:</p><pre><code> [download] [1/10] downloading A
 [copy    ] [1/ ?] copying A
 [download] [2/10] downloading B
 [copy    ] [2/ ?] copying B</code></pre><h3>Example of using with Perinci::CmdLine</h3><p>If you use Perinci::CmdLine, you can mark your function as expecting a Progress::Any object and it will be supplied to you in a special argument "-progress":</p><pre><code> use File::chdir;
 use Perinci::CmdLine;
 $SPEC{check_dir} = {
     v =&gt; 1.1,
     args =&gt; {
         dir =&gt; {summary=&gt;"Path to check", schema=&gt;"str*", req=&gt;1, pos=&gt;0},
     },
     features =&gt; {progress=&gt;1},
 };
 sub check_dir {
     my %args = @_;
     my $progress = $args{-progress};
     my $dir = $args{dir};
     (-d $dir) or return [412, "No such dir: $dir"];
     local $CWD = $dir;
     opendir my($dh), $dir;
     my @ent = readdir($dh);
     $progress-&gt;pos(0);
     $progress-&gt;target(scalar @ent);
     for (@ent) {
         # do the check ...
         $progress-&gt;update(message =&gt; $_);
         sleep 1;
     }
     $progress-&gt;finish;
     [200];
 }
 Perinci::CmdLine-&gt;new(url =&gt; '/main/check_dir')-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Progress::Any&quot; is an interface for applications that want to display progress to users. It decouples progress updating and output, rather similar to how Log::Any decouples log producers and consumers (output). The API is also rather similar to Log::Any, except <i>Adapter</i> is called <i>Output</i> and <i>category</i> is called <i>task</i>.</p>
<p>Progress::Any records position/target and calculates elapsed time, estimated remaining time, and percentage of completion. One or more output modules (Progress::Any::Output::*) display this information.</p>
<p>In your modules, you typically only need to use Progress::Any, get one or more indicators, set target and update it during work. In your application, you use Progress::Any::Output and set/add one or more outputs to display the progress (you'll need to install one of the output modules as they are not included in this minimal distribution). By setting output only in the application and not in modules, you separate the formatting/display concern from the logic.</p>
<p>Screenshots:</p> <h2>STATUS</h2>
<p>API might still change, will be stabilized in 1.0.</p>
<p>The list of features:</p>
<ul> <li>multiple progress indicators <p>You can use different indicator for each task/subtask.</p> </li> <li>customizable output <p>Output is handled by one of &quot;Progress::Any::Output::*&quot; modules. Currently available outputs: &quot;Null&quot; (no output), &quot;TermMessage&quot; (display as simple message on terminal), &quot;TermProgressBarColor&quot; (display as color progress bar on terminal), &quot;LogAny&quot; (log using Log::Any), &quot;Callback&quot; (call a subroutine). Other possible output ideas: IM/Twitter/SMS, GUI, web/AJAX, remote/RPC (over Riap for example, so that Perinci::CmdLine-based command-line clients can display progress update from remote functions).</p> </li> <li>multiple outputs <p>One or more outputs can be used to display one or more indicators.</p> </li> <li>hierarchical progress <p>A task can be divided into subtasks. If a subtask is updated, its parent task (and its parent, and so on) are also updated proportionally.</p> </li> <li>message <p>Aside from setting a number/percentage, allow including a message when updating indicator.</p> </li> <li>undefined target <p>Target can be undefined, so a bar output might not show any bar (or show them, but without percentage indicator), but can still show messages.</p> </li> <li>retargetting <p>Target can be changed in the middle of things.</p> </li>
</ul> <h2>EXPORTS</h2> <h3>$progress =&gt; OBJ</h3>
<p>The root indicator. Equivalent to:</p>

<pre> Progress::Any-&gt;get_indicator(task =&gt; '')
</pre> <h2>ATTRIBUTES</h2>
<p>Below are the attributes of an indicator/task:</p> <h3>task</h3>
<p>String. Default: from caller's package, or &quot;main&quot;.</p>
<p>Task name. If not specified will be set to caller's package (&quot;::&quot; will be replaced with &quot;.&quot;), e.g. if you are calling this method from &quot;Foo::Bar::baz()&quot;, then task will be set to &quot;Foo.Bar&quot;. If caller is code inside eval, &quot;main&quot; will be used instead.</p> <h3>title</h3>
<p>String. Default: task name.</p>
<p>Specify task title. Task title is a longer description for a task and can contain spaces and other characters. It is displayed in some outputs, as well as using %t in &quot;fill_template()&quot;. For example, for a task called &quot;copy&quot;, its title might be &quot;Copying files to remote server&quot;.</p> <h3>target</h3>
<p>Non-negative number. Default: 0.</p>
<p>The total number of items to finish. Can be set to undef to mean that we don't know (yet) how many items there are to finish (in which case, we cannot estimate percent of completion and remaining time).</p> <h3>pos</h3>
<p>Non-negative number. Default: 0.</p>
<p>The number of items that are already done. It cannot be larger than &quot;target&quot;, if &quot;target&quot; is defined. If &quot;target&quot; is set to a value smaller than &quot;pos&quot; or &quot;pos&quot; is set to a value larger than &quot;target&quot;, &quot;pos&quot; will be changed to be &quot;target&quot;.</p> <h3>state</h3>
<p>String. Default: &quot;stopped&quot;.</p>
<p>State of task/indicator. Either: &quot;stopped&quot;, &quot;started&quot;, or &quot;finished&quot;. Initially it will be set to &quot;stopped&quot;, which means elapsed time won't be running and will stay at 0. &quot;update()&quot; will set the state to &quot;started&quot; to get elapsed time to run. At the end of task, you can call &quot;finish()&quot; (or alternatively set &quot;state&quot; to &quot;finished&quot;) to stop the elapsed time again.</p>
<p>The difference between &quot;stopped&quot; and &quot;finished&quot; is: when &quot;target&quot; and &quot;pos&quot; are both at 0, percent completed is assumed to be 0% when state is &quot;stopped&quot;, but 100% when state is &quot;finished&quot;.</p> <h2>METHODS</h2> <h3>get_indicator</h3>
<p>Usage:</p>

<pre> Progress::Any-&gt;get_indicator(%args) =&gt; obj
</pre>
<p>Get a progress indicator for a certain task. %args contain attribute values, at least &quot;task&quot; must be specified.</p>
<p>Note that this module maintains a list of indicator singleton objects for each task (in %indicators package variable), so subsequent &quot;get_indicator()&quot; for the same task will return the same object.</p> <h3>update</h3>
<p>Usage:</p>

<pre> $progress-&gt;update(%args)
</pre>
<p>Update indicator. Will also, usually, update associated output(s) if necessary.</p>
<p>Arguments:</p>
<ul> <li>pos =&gt; NUM <p>Set the new position. If unspecified, defaults to current position + 1. If pos is larger than target, outputs will generally still show 100%. Note that fractions are allowed.</p> </li> <li>message =&gt; str|code <p>Set a message to be displayed when updating indicator.</p> <p>Aside from a string, you can also pass a coderef here. It can be used to delay costly calculation. The message will only be calculated when actually sent to output.</p> </li> <li>priority =&gt; str (&quot;normal&quot;|&quot;low&quot;|&quot;high&quot;, default: &quot;normal&quot;) <p>Set importance level of this update. Default is &quot;normal&quot;. Output can choose to ignore updates lower than a certain level.</p> </li> <li>state =&gt; STR <p>Can be set to &quot;finished&quot; to finish a task.</p> </li> <li>force_update =&gt; BOOL <p>Default false. Some outputs choose only to update themselves after a certain amount of time or number of updates have passed; this forces their update.</p> </li>
</ul> <h3>finish</h3>
<p>Usage:</p>

<pre> $progress-&gt;finish(%args)
</pre>
<p>Equivalent to:</p>

<pre> $progress-&gt;update(
     ( pos =&gt; $progress-&gt;target ) x !!defined($progress-&gt;target),
     state =&gt; 'finished',
     %args,
 );
</pre> <h3>reset</h3>
<p>Usage:</p>

<pre> $progress-&gt;reset(%args)
</pre>
<p>Equivalent to:</p>

<pre> $progress-&gt;update(
     pos =&gt; 0,
     state =&gt; 'started',
     %args,
 );
</pre> <h3>start</h3>
<p>Usage:</p>

<pre> $progress-&gt;start()
</pre>
<p>Set state to &quot;started&quot;.</p> <h3>stop</h3>
<p>Usage:</p>

<pre> $progress-&gt;stop()
</pre>
<p>Set state to &quot;stopped&quot;.</p> <h3>elapsed</h3>
<p>Usage:</p>

<pre> $progress-&gt;elapsed() =&gt; float
</pre>
<p>Get elapsed time. Just like a stop-watch, when state is &quot;started&quot; elapsed time will run and when state is &quot;stopped&quot;, it will freeze.</p> <h3>remaining</h3>
<p>Usage:</p>

<pre> $progress-&gt;remaining() =&gt; undef|float
</pre>
<p>Give estimated remaining time until task is finished, which will depend on how fast the &quot;update()&quot; is called, i.e. how fast &quot;pos&quot; is approaching &quot;target&quot;. Will be undef if &quot;target&quot; is undef.</p> <h3>total_remaining</h3>
<p>Usage:</p>

<pre> $progress-&gt;total_remaining() =&gt; undef|FLOAT
</pre>
<p>Give estimated remaining time added by all its subtasks' remaining. Return undef if any one of those time is undef.</p> <h3>total_pos</h3>
<p>Usage:</p>

<pre> $progress-&gt;total_pos() =&gt; float
</pre>
<p>Total of indicator's pos and all of its subtasks'.</p> <h3>total_target</h3>
<p>Usage:</p>

<pre> $progress-&gt;total_target() =&gt; undef|float
</pre>
<p>Total of indicator's target and all of its subtasks'. Return undef if any one of those is undef.</p> <h3>percent_complete</h3>
<p>Usage:</p>

<pre> $progress-&gt;percent_complete() =&gt; undef|float
</pre>
<p>Give percentage of completion, calculated using &quot;total_pos / total_target * 100&quot;. Undef if total_target is undef.</p> <h3>fill_template</h3>
<p>Usage:</p>

<pre> $progress-&gt;fill_template($template) =&gt; str
</pre>
<p>Fill template with values, like in &quot;sprintf()&quot;. Usually used by output modules. Available templates:</p>
<ul> <li>&quot;%(width)n&quot; <p>Task name (the value of the &quot;task&quot; attribute). &quot;width&quot; is optional, an integer, like in &quot;sprintf()&quot;, can be negative to mean left-justify instead of right.</p> </li> <li>&quot;%(width)t&quot; <p>Task title (the value of the &quot;title&quot; attribute).</p> </li> <li>&quot;%(width)e&quot; <p>Elapsed time (the result from the &quot;elapsed()&quot; method). Currently using Time::Duration concise format, e.g. 10s, 1m40s, 16m40s, 1d4h, and so on. Format might be configurable and localizable in the future. Default width is -8. Examples:</p>  <pre> 2m30s
 10s
    </pre> </li> <li>&quot;%(width)r&quot; <p>Estimated remaining time (the result of the &quot;total_remaining()&quot; method). Currently using Time::Duration concise format, e.g. 10s, 1m40s, 16m40s, 1d4h, and so on. Will show &quot;?&quot; if unknown. Format might be configurable and localizable in the future. Default width is -8. Examples:</p>  <pre> 1m40s
 5s
    </pre> </li> <li>&quot;%(width)R&quot; <p>Estimated remaining time <i>or</i> elapsed time, if estimated remaining time is not calculatable (e.g. when target is undefined). Format might be configurable and localizable in the future. Default width is -(8+1+7). Examples:</p>  <pre> 30s left
 1m40s elapsed
    </pre> </li> <li>&quot;%(width).(prec)p&quot; <p>Percentage of completion (the result of the &quot;percent_complete()&quot; method). &quot;width&quot; and &quot;precision&quot; are optional, like %f in Perl's &quot;sprintf()&quot;, default is &quot;%3.0p&quot;. If percentage is unknown (due to target being undef), will show &quot;?&quot;.</p> </li> <li>&quot;%(width)P&quot; <p>Current position (the result of the &quot;total_pos()&quot; method).</p> </li> <li>&quot;%(width)T&quot; <p>Target (the result of the &quot;total_target()&quot; method). If undefined, will show &quot;?&quot;.</p> </li> <li>%m <p>Message (the &quot;update()&quot; parameter). If message is unspecified, will show empty string.</p> </li> <li>&quot;%%&quot; <p>A literal &quot;%&quot; sign.</p> </li>
</ul>  <h2>ENVIRONMENT</h2> <h3>PROGRESS</h3>
<p>Boolean. Default 1. Can be set to 0 to supress display progress output.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Progress-Any&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Progress-Any&gt;.</p> <h2>SEE ALSO</h2>
<p>Progress::Any::Examples distribution contains example scripts.</p>
<p>Other progress modules on CPAN: Term::ProgressBar, Term::ProgressBar::Simple, Time::Progress, among others.</p>
<p>Output modules: &quot;Progress::Any::Output::*&quot;. You need to install at least one module to actually see progress being outputted/displayed somewhere, e.g. &lt;&gt; to Progress::Any::Output::TermProgressBarColor.</p>
<p>See examples on how Progress::Any is used by other modules: Perinci::CmdLine (supplying progress object to functions), Git::Bunch (using progress object).</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Steven Haryanto &lt;stevenharyanto@gmail.com&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022, 2020, 2018, 2015, 2014, 2013, 2012 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Progress-Any&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
