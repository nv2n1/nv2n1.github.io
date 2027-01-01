---
title: "Devel::NYTProf(3)"
name: "devel-nytprof"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-nytprof/"
description: "Devel::NYTProf – Powerful fast feature-rich Perl source code profiler"
---

<p>Devel::NYTProf – Powerful fast feature-rich Perl source code profiler</p> <h2>SYNOPSIS</h2>
<pre><code>  # profile code and write database to ./nytprof.out
  perl -d:NYTProf some_perl.pl
  # convert database into a set of html files, e.g., ./nytprof/index.html
  # and open a web browser on the nytprof/index.html file
  nytprofhtml --open
  # or into comma separated files, e.g., ./nytprof/*.csv
  nytprofcsv</code></pre><p>Tim Bunce has often given talks on profiling perl code, including a detailed look at how to use NYTProf and how to optimize your code. A video of his YAPC::NA 2014 talk can be found at &lt;https://youtu.be/T7EK6RZAnEA&gt;</p><h2>DESCRIPTION</h2>
<p>Devel::NYTProf is a powerful, fast, feature-rich perl source code profiler.</p>
<ul> <li>Performs per-line statement profiling for fine detail</li> <li>Performs per-subroutine statement profiling for overview</li> <li>Performs per-opcode profiling for slow perl builtins</li> <li>Performs per-block statement profiling (the first profiler to do so)</li> <li>Accounts correctly for time spent after calls return</li> <li>Performs inclusive and exclusive timing of subroutines</li> <li>Subroutine times are per calling location (a powerful feature)</li> <li>Can profile compile-time activity, just run-time, or just END time</li> <li>Uses novel techniques for efficient profiling</li> <li>Sub-microsecond (100ns) resolution on supported systems</li> <li>Very fast - the fastest statement and subroutine profilers for perl</li> <li>Handles applications that fork, with no performance cost</li> <li>Immune from noise caused by profiling overheads and I/O</li> <li>Program being profiled can stop/start the profiler</li> <li>Generates richly annotated and cross-linked html reports</li> <li>Captures source code, including string evals, for stable results</li> <li>Trivial to use with mod_perl - add one line to httpd.conf</li> <li>Includes an extensive test suite</li> <li>Tested on very large codebases</li>
</ul>
<p>NYTProf is effectively two profilers in one: a statement profiler, and a subroutine profiler.</p> <h3>Statement Profiling</h3>
<p>The statement profiler measures the time between entering one perl statement and entering the next. Whenever execution reaches a new statement, the time since entering the previous statement is calculated and added to the time associated with the line of the source file that the previous statement starts on.</p>
<p>By default the statement profiler also determines the first line of the current block and the first line of the current statement, and accumulates times associated with those.</p>
<p>Another innovation unique to NYTProf is automatic compensation for a problem inherent in simplistic statement-to-statement timing. Consider a statement that calls a subroutine and then performs some other work that doesn't execute new statements, for example:</p>

<pre>  foo(...) + mkdir(...);
</pre>
<p>In all other statement profilers the time spent in remainder of the expression (mkdir in the example) will be recorded as having been spent <i>on the last</i> <i>statement executed in </i><b><i>foo()</i></b>! Here's another example:</p>

<pre>  while (&lt;&gt;) {
     ...
     1;
  }
</pre>
<p>After the first time around the loop, any further time spent evaluating the condition (waiting for input in this example) would be recorded as having been spent <i>on the last statement executed in the loop</i>! (Until perl bug #60954 is fixed this problem still applies to some loops. For more information see &lt;http://rt.perl.org/rt3/Ticket/Display.html?id=60954&gt;)</p>
<p>NYTProf avoids these problems by intercepting the opcodes which indicate that control is returning into some previous statement and adjusting the profile accordingly.</p>
<p>The statement profiler naturally generates a lot of data which is streamed out to a file in a very compact format. NYTProf takes care to not include the measurement and writing overheads in the profile times (some profilers produce 'noisy' data due to periodic stdio flushing).</p> <h3>Subroutine Profiling</h3>
<p>The subroutine profiler measures the time between entering a subroutine and leaving it. It then increments a call count and accumulates the duration. For each subroutine called, separate counts and durations are stored <i>for each</i> <i>location that called the subroutine</i>.</p>
<p>Subroutine entry is detected by intercepting the &quot;entersub&quot; opcode. Subroutine exit is detected via perl's internal save stack. As a result the subroutine profiler is both fast and robust.</p>
<p><i>Subroutine Recursion</i></p>
<p>For subroutines that recurse directly or indirectly, such as Error::try, the inclusive time is only measured for the outer-most call.</p>
<p>The inclusive times of recursive calls are still measured and are accumulated separately. Also the 'maximum recursion depth' per calling location is recorded.</p>
<p><i>Goto &amp;Subroutine</i></p>
<p>Perl implements a &quot;goto &amp;destination&quot; as a &quot;return&quot; followed by a call to &amp;destination, so that's how it will appear in the report.</p>
<p>The &quot;goto&quot; will be shown with a very short time because it's effectively just a &quot;return&quot;. The &amp;destination sub will show a call <i>not</i> from the location of the &quot;goto&quot; but from the location of the call to the sub that performed the &quot;goto&quot;.</p>
<p><b><i>accept()</i></b><i></i></p>
<p>The perl built-in <b>accept()</b> function waits listening for a connection on a socket, and so is a key part of pure-perl network service applications.</p>
<p>The time spent waiting for a remotely initiated connection can be relatively high but is not relevant to the performance of the application. So the <b>accept()</b> function is treated as a special case. The subroutine profiler discounts the time spent in the <b>accept()</b> function. It does this in a way that also discounts that time from all the callers up the call stack. The effect on the reports is that all <b>accept()</b> calls appear to be instant.</p>
<p>The <i>statement</i> profiler still shows the time actually spent in the statement that executed the <b>accept()</b> call.</p> <h3>Application Profiling</h3>
<p>NYTProf records extra information in the data file to capture details that may be useful when analyzing the performance. It also records the filename and line ranges of all the subroutines.</p>
<p>NYTProf can profile applications that fork, and does so with no loss of performance. NYTProf detects the fork and starts writing a new profile file with the pid appended to the filename. Since nytprofhtml only works with a single profile file you may want to merge multiple files using nytprofmerge.</p> <h3>Fast Profiling</h3>
<p>The NYTProf profiler is written almost entirely in C and great care has been taken to ensure it's very efficient.</p> <h3>Apache Profiling</h3>
<p>Just add one line near the start of your httpd.conf file:</p>

<pre>  PerlModule Devel::NYTProf::Apache
</pre>
<p>By default you'll get a <i>/tmp/nytprof.$$.out</i> file for the parent process and a <i>/tmp/nytprof.$parent.out.$$</i> file for each worker process.</p>
<p>NYTProf takes care to detect when control is returning back from perl to mod_perl so time spent in mod_perl (such as waiting for the next request) does not get allocated to the last statement executed.</p>
<p>Works with mod_perl 1 and 2. See Devel::NYTProf::Apache for more information.</p> <h2>PROFILING</h2>
<p>Usually you'd load Devel::NYTProf on the command line using the perl -d option:</p>

<pre>  perl -d:NYTProf some_perl.pl
</pre>
<p>To save typing the ':NYTProf' you could set the &quot;PERL5DB&quot; environment variable:</p>

<pre>  PERL5DB='use Devel::NYTProf'
</pre>
<p>and then just perl -d would work:</p>

<pre>  perl -d some_perl.pl
</pre>
<p>Or you can avoid the need to add the -d option at all by using the &quot;PERL5OPT&quot; environment variable|perlrun/PERL5OPT&gt;:</p>

<pre>  PERL5OPT=-d:NYTProf
</pre>
<p>That's also very handy when you can't alter the perl command line being used to run the script you want to profile. Usually you'll want to enable the &quot;addpid=1&quot; option to ensure any nested invocations of perl don't overwrite the profile.</p> <h2>NYTPROF ENVIRONMENT VARIABLE</h2>
<p>The behavior of Devel::NYTProf may be modified by setting the environment variable &quot;NYTPROF&quot;. It is possible to use this environment variable to effect multiple setting by separating the values with a &quot;:&quot;. For example:</p>

<pre>  export NYTPROF=trace=2:start=init:file=/tmp/nytprof.out
</pre>
<p>Any colon or equal characters in a value can be escaped by preceding them with a backslash.</p> <h3>addpid=1</h3>
<p>Append the current process id to the end of the filename.</p>
<p>This avoids concurrent, or consecutive, processes from overwriting the same file. If a fork is detected during profiling then the child process will automatically add the process id to the filename.</p> <h3>addtimestamp=1</h3>
<p>Append the current time, as integer epoch seconds, to the end of the filename.</p> <h3>trace=N</h3>
<p>Set trace level to N. 0 is off (the default). Higher values cause more detailed trace output. Trace output is written to STDERR or wherever the &quot;log=F&quot; option has specified.</p> <h3>log=F</h3>
<p>Specify the name of the file that &quot;trace=N&quot; output should be written to.</p> <h3>start=...</h3>
<p>Specify at which phase of program execution the profiler should be enabled:</p>

<pre>  start=begin - start immediately (the default)
  start=init  - start at beginning of INIT phase (after compilation/use/BEGIN)
  start=end   - start at beginning of END phase
  start=no    - don't automatically start
</pre>
<p>The start=no option is handy if you want to explicitly control profiling by calling <b>DB::enable_profile()</b> and <b>DB::disable_profile()</b> yourself. See &quot;RUN-TIME CONTROL OF PROFILING&quot;.</p>
<p>The start=init option is handy if you want to avoid profiling the loading and initialization of modules.</p> <h3>optimize=0</h3>
<p>Disable the perl optimizer.</p>
<p>By default NYTProf leaves perl's optimizer enabled. That gives you more accurate profile timing overall, but can lead to <i>odd</i> statement counts for individual sets of lines. That's because the perl's peephole optimizer has effectively rewritten the statements but you can't see what the rewritten version looks like.</p>
<p>For example:</p>

<pre>  1     if (...) {
  2         return;
  3     }
</pre>
<p>may be rewritten as</p>

<pre>  1    return if (...)
</pre>
<p>so the profile won't show a statement count for line 2 in your source code because the &quot;return&quot; was merged into the &quot;if&quot; statement on the preceding line.</p>
<p>Also 'empty' statements like &quot;1;&quot; are removed entirely. Such statements are empty because the optimizer has already removed the pointless constant in void context. It then goes on to remove the now empty statement (in perl &gt;= 5.13.7).</p>
<p>Using the &quot;optimize=0&quot; option disables the optimizer so you'll get lower overall performance but more accurately assigned statement counts.</p>
<p>If you find any other examples of the effect of optimizer on NYTProf output (other than performance, obviously) please let us know.</p> <h3>subs=0</h3>
<p>Set to 0 to disable the collection of subroutine caller and timing details.</p> <h3>blocks=1</h3>
<p>Set to 1 to enable the determination of block and subroutine location per statement. This makes the profiler about 50% slower (as of July 2008) and produces larger output files, but you gain some valuable insight in where time is spent in the blocks within large subroutines and scripts.</p> <h3>stmts=0</h3>
<p>Set to 0 to disable the statement profiler. (Implies &quot;blocks=0&quot;.) The reports won't contain any statement timing detail.</p>
<p>This significantly reduces the overhead of the profiler and can also be useful for profiling large applications that would normally generate a very large profile data file.</p> <h3>calls=N</h3>
<p>This option is <i>new and experimental</i>.</p>
<p>With calls=1 (the default) subroutine call <i>return</i> events are emitted into the data stream as they happen. With calls=2 subroutine call <i>entry</i> events are also emitted. With calls=0 no subroutine call events are produced. This option depends on the &quot;subs&quot; option being enabled, which it is by default.</p>
<p>The nytprofcalls utility can be used to process this data. It too is <i>new</i> <i>and experimental</i> and so likely to change.</p>
<p>The subroutine profiler normally gathers data in memory and outputs a summary when the profile data is being finalized, usually when the program has finished. The summary contains aggregate information for all the calls from one location to another, but the details of individual calls have been lost. The calls option enables the recording of individual call events and thus more detailed analysis and reporting of that data.</p> <h3>leave=0</h3>
<p>Set to 0 to disable the extra work done by the statement profiler to allocate times accurately when returning into the middle of statement. For example leaving a subroutine and returning into the middle of statement, or re-evaluating a loop condition.</p>
<p>This feature also ensures that in embedded environments, such as mod_perl, the last statement executed doesn't accumulate the time spent 'outside perl'.</p> <h3>findcaller=1</h3>
<p>Force NYTProf to recalculate the name of the caller of the each sub instead of 'inheriting' the name calculated when the caller was entered. (Rarely needed, but might be useful in some odd cases.)</p> <h3>use_db_sub=1</h3>
<p>Set to 1 to enable use of the traditional <b>DB::DB()</b> subroutine to perform profiling, instead of the faster 'opcode redirection' technique that's used by default. Also effectively sets &quot;leave=0&quot; (see above).</p>
<p>The default 'opcode redirection' technique can't profile subroutines that were compiled before NYTProf was loaded. So using use_db_sub=1 can be useful in cases where you can't load the profiler early in the life of the application.</p>
<p>Another side effect of &quot;use_db_sub=1&quot; is that it enables recording of the source code of the &quot;perl -e '...'&quot; and &quot;perl -&quot; input for old versions of perl. See also &quot;savesrc=0&quot;.</p> <h3>savesrc=0</h3>
<p>Disable the saving of source code.</p>
<p>By default NYTProf saves a copy of all source code into the profile data file. This makes the file self-contained, so the reporting tools no longer depend on having the unmodified source code files available.</p>
<p>With &quot;savesrc=0&quot; some source code is still saved: the arguments to the &quot;perl -e&quot; option, the script fed to perl via STDIN when using &quot;perl -&quot;, and the source code of string evals.</p>
<p>Saving the source code of string evals requires perl version 5.8.9+, 5.10.1+, or 5.12 or later.</p>
<p>Saving the source code of the &quot;perl -e '...'&quot; or &quot;perl -&quot; input requires either a recent perl version, as above, or setting the &quot;use_db_sub=1&quot; option.</p> <h3>slowops=N</h3>
<p>Profile perl opcodes that can be slow. These include opcodes that make system calls, such as &quot;print&quot;, &quot;read&quot;, &quot;sysread&quot;, &quot;socket&quot; etc., plus regular expression opcodes like &quot;subst&quot; and &quot;match&quot;.</p>
<p>If &quot;N&quot; is 0 then slowops profiling is disabled.</p>
<p>If &quot;N&quot; is 1 then all the builtins are treated as being defined in the &quot;CORE&quot; package. So times for &quot;print&quot; calls from anywhere in your code are merged and accounted for as calls to an xsub called &quot;CORE::print&quot;.</p>
<p>If &quot;N&quot; is 2 (the default) then builtins are treated as being defined in the package that calls them. So calls to &quot;print&quot; from package &quot;Foo&quot; are treated as calls to an xsub called &quot;Foo::CORE:print&quot;. Note the single colon after CORE.</p>
<p>The opcodes are currently profiled using their internal names, so &quot;printf&quot; is &quot;prtf&quot; and the &quot;-x&quot; file test is &quot;fteexec&quot;. This may change in future.</p>
<p>Opcodes that call subroutines, perhaps by triggering a FETCH from a tied variable, currently appear in the call tree as the caller of the sub. This is likely to change in future.</p> <h3>usecputime=1</h3>
<p>This option has been removed. Profiling won't be enabled if set.</p>
<p>Use the &quot;clock=N&quot; option to select a high-resolution CPU time clock, if available on your system, instead. That will give you higher resolution and work for the subroutine profiler as well.</p> <h3>file=...</h3>
<p>Specify the output file to write profile data to (default: './nytprof.out').</p> <h3>compress=...</h3>
<p>Specify the compression level to use, if NYTProf is compiled with compression support. Valid values are 0 to 9, with 0 disabling compression. The default is 6 as higher values yield little extra compression but the cpu cost starts to rise significantly. Using level 1 still gives you a significant reduction in file size.</p>
<p>If NYTProf was not compiled with compression support, this option is silently ignored.</p> <h3>clock=N</h3>
<p>Systems which support the clock_gettime() system call typically support several clocks. By default NYTProf uses CLOCK_MONOTONIC.</p>
<p>This option enables you to select a different clock by specifying the integer id of the clock (which may vary between operating system types). If the clock you select isn't available then CLOCK_REALTIME is used.</p>
<p>See &quot;CLOCKS&quot; for more information.</p> <h3>sigexit=1</h3>
<p>When perl exits normally it runs any code defined in &quot;END&quot; blocks. NYTProf defines an END block that finishes profiling and writes out the final profile data.</p>
<p>If the process ends due to a signal then END blocks are not executed so the profile will be incomplete and unusable. The &quot;sigexit&quot; option tells NYTProf to catch some signals (e.g. INT, HUP, PIPE, SEGV, BUS) and ensure a usable profile by executing:</p>

<pre>    DB::finish_profile();
    exit 1;
</pre>
<p>You can also specify which signals to catch in this way by listing them, separated by commas, as the value of the option (case is not significant):</p>

<pre>    sigexit=int,hup
</pre> <h3>posix_exit=1</h3>
<p>The NYTProf subroutine profiler normally detects calls to POSIX::_exit() (which exits the process without running END blocks) and automatically calls DB::finish_profile() for you, so NYTProf 'just works'.</p>
<p>When using the &quot;subs=0&quot; option to disable the subroutine profiler the &quot;posix_exit&quot; option can be used to tell NYTProf to take other steps to arrange for DB::finish_profile() to be called before POSIX::_exit().</p> <h3>libcexit=1</h3>
<p>Arranges for &quot;finish_profile&quot; to be called via the C library atexit() function. This may help some tricky cases where the process may exit without perl executing the &quot;END&quot; block that NYTProf uses to call /<b>finish_profile()</b>.</p> <h3>endatexit=1</h3>
<p>Sets the PERL_EXIT_DESTRUCT_END flag in the PL_exit_flags of the perl interpreter. This makes perl run &quot;END&quot; blocks in <b>perl_destruct()</b> instead of <b>perl_run()</b> which may help in cases, like Apache, where perl is embedded but <b>perl_run()</b> isn't called.</p> <h3>forkdepth=N</h3>
<p>When a perl process that is being profiled executes a <b>fork()</b> the child process is also profiled. The forkdepth option can be used to control this. If forkdepth is zero then profiling will be disabled in the child process.</p>
<p>If forkdepth is greater than zero then profiling will be enabled in the child process and the forkdepth value in that process is decremented by one.</p>
<p>If forkdepth is -1 (the default) then there's no limit on the number of generations of children that are profiled.</p> <h3>nameevals=0</h3>
<p>The 'file name' of a string eval is normally a string like &quot;&quot;(eval N)&quot;&quot;, where &quot;N&quot; is a sequence number. By default NYTProf asks perl to give evals more informative names like &quot;&quot;(eval N)[file:line]&quot;&quot;, where &quot;file&quot; and &quot;line&quot; are the file and line number where the string &quot;eval&quot; was executed.</p>
<p>The &quot;nameevals=0&quot; option can be used to disable the more informative names and return to the default behaviour. This may be need in rare cases where the application code is sensitive to the name given to a &quot;eval&quot;. (The most common case in when running test suites undef NYTProf.)</p>
<p>The downside is that the NYTProf reporting tools are less useful and may get confused if this option is used.</p> <h3>nameanonsubs=0</h3>
<p>The name of a anonymous subroutine is normally &quot;&quot;__ANON__&quot;&quot;. By default NYTProf asks perl to give anonymous subroutines more informative names like &quot;&quot;__ANON__[file:line]&quot;&quot;, where &quot;file&quot; and &quot;line&quot; are the file and line number where the anonymous subroutine was defined.</p>
<p>The &quot;nameanonsubs=0&quot; option can be used to disable the more informative names and return to the default behaviour. This may be need in rare cases where the application code is sensitive to the name given to a anonymous subroutines. (The most common case in when running test suites undef NYTProf.)</p>
<p>The downside is that the NYTProf reporting tools are less useful and may get confused if this option is used.</p> <h2>RUN-TIME CONTROL OF PROFILING</h2>
<p>You can profile only parts of an application by calling <b>DB::disable_profile()</b> to stop collecting profile data, and calling <b>DB::enable_profile()</b> to start collecting profile data.</p>
<p>Using the &quot;start=no&quot; option lets you leave the profiler disabled initially until you call <b>DB::enable_profile()</b> at the right moment. You still need to load Devel::NYTProf as early as possible, even if you don't call <b>DB::enable_profile()</b> until much later. That's because any code that's compiled before Devel::NYTProf is loaded will not be profiled by default. See also &quot;use_db_sub=1&quot;.</p>
<p>The profile output file can't be used until it's been properly completed and closed. Calling <b>DB::disable_profile()</b> doesn't do that. To make a profile file usable before the profiled application has completed you can call <b>DB::finish_profile()</b>. Alternatively you could call DB::enable_profile($newfile).</p>
<p>Always call the <b>DB::enable_profile()</b>, <b>DB::disable_profile()</b> or <b>DB::finish_profile()</b> function with the &quot;DB::&quot; prefix as shown because you can't import them. They're provided automatically when NYTProf is in use.</p> <h3>disable_profile</h3>
<pre>  DB::disable_profile()
</pre>
<p>Stops collection of profile data until <b>DB:enable_profile()</b> is called.</p>
<p>Subroutine calls which were made while profiling was enabled and are still on the call stack (have not yet exited) will still have their profile data collected when they exit. Compare with &quot;finish_profile&quot; below.</p> <h3>enable_profile</h3>
<pre>  DB::enable_profile($newfile)
  DB::enable_profile()
</pre>
<p>Enables collection of profile data. If $newfile is specified the profile data will be written to $newfile (after completing and closing the previous file, if any). If $newfile already exists it will be deleted first. If <b>DB::enable_profile()</b> is called without a filename argument then profile data will continue to be written to the current file (nytprof.out by default).</p> <h3>finish_profile</h3>
<pre>  DB::finish_profile()
</pre>
<p>Calls <b>DB::disable_profile()</b>, then completes the profile data file by writing subroutine profile data, and then closes the file. The in memory subroutine profile data is then discarded.</p>
<p>Normally NYTProf arranges to call <b>finish_profile()</b> for you via an END block.</p> <h2>DATA COLLECTION AND INTERPRETATION</h2>
<p>NYTProf tries very hard to gather accurate information. The nature of the internals of perl mean that, in some cases, the information that's gathered is accurate but surprising. In some cases it can appear to be misleading. (Of course, in some cases it may actually be plain wrong. Caveat lector.)</p> <h3>If Statement and Subroutine Timings Don't Match</h3>
<p>NYTProf has two profilers: a statement profiler that's invoked when perl moves from one perl statement to another, and a subroutine profiler that's invoked when perl calls or returns from a subroutine.</p>
<p>The individual statement timings for a subroutine usually add up to slightly less than the exclusive time for the subroutine. That's because the handling of the subroutine call and return overheads is included in the exclusive time for the subroutine. The difference may only be a few microseconds but that may become noticeable for subroutines that are called hundreds of thousands of times.</p>
<p>The statement profiler keeps track how much time was spent on overheads, like writing statement profile data to disk. The subroutine profiler subtracts the overheads that have accumulated between entering and leaving the subroutine in order to give a more accurate profile. The statement profiler is generally very fast because most writes get buffered for zip compression so the profiler overhead per statement tends to be very small, often a single 'tick'. The result is that the accumulated overhead is quite noisy. This becomes more significant for subroutines that are called frequently and are also fast. This may be another, smaller, contribution to the discrepancy between statement time and exclusive times.</p> <h3>If Headline Subroutine Timings Don't Match the Called Subs</h3>
<p>Overall subroutine times are reported with a headline like &quot;spent 10s (2+8) within ...&quot;. In this example, 10 seconds were spent inside the subroutine (the &quot;inclusive time&quot;) and, of that, 8 seconds were spent in subroutines called by this one. That leaves 2 seconds as the time spent in the subroutine code itself (the &quot;exclusive time&quot;, sometimes also called the &quot;self time&quot;).</p>
<p>The report shows the source code of the subroutine. Lines that make calls to other subroutines are annotated with details of the time spent in those calls.</p>
<p>Sometimes the sum of the times for calls made by the lines of code in the subroutine is less than the inclusive-exclusive time reported in the headline (10-2 = 8 seconds in the example above).</p>
<p>What's happening here is that calls to other subroutines are being made but NYTProf isn't able to determine the calling location correctly so the calls don't appear in the report in the correct place.</p>
<p>Using an old version of perl is one cause (see below). Another is calling subroutines that exit via &quot;goto &amp;sub;&quot; - most frequently encountered in AUTOLOAD subs and code using the Memoize module.</p>
<p>In general the overall subroutine timing is accurate and should be trusted more than the sum of statement or nested sub call timings.</p> <h3>Perl 5.10.1+ (or else 5.8.9+) is Recommended</h3>
<p>These versions of perl yield much more detailed information about calls to BEGIN, CHECK, INIT, and END blocks, the code handling tied or overloaded variables, and callbacks from XS code.</p>
<p>Perl 5.12 will hopefully also fix an inaccuracy in the timing of the last statement and the condition clause of some kinds of loops: &lt;http://rt.perl.org/rt3/Ticket/Display.html?id=60954&gt;</p> <h3>eval $string</h3>
<p>Perl treats each execution of a string eval (&quot;eval $string;&quot; not &quot;eval { ... }&quot;) as a distinct file, so NYTProf does as well. The 'files' are given names with this structure:</p>

<pre>        (eval $sequence)[$filename:$line]
</pre>
<p>for example &quot;&quot;(eval 93)[/foo/bar.pm:42]&quot;&quot; would be the name given to the 93rd execution of a string eval by that process and, in this case, the 93rd eval happened to be one at line 42 of &quot;/foo/bar.pm&quot;.</p>
<p>Nested string evals can give rise to file names like</p>

<pre>        (eval 1047)[(eval 93)[/foo/bar.pm:42]:17]
</pre>
<p><i>Merging Evals</i></p>
<p>Some applications execute a great many string eval statements. If NYTProf generated a report page for each one it would not only slow report generation but also make the overall report less useful by scattering performance data too widely. On the other hand, being able to see the actual source code executed by an eval, along with the timing details, is often <i>very</i> useful.</p>
<p>To try to balance these conflicting needs, NYTProf currently <i>merges</i> <i>uninteresting string eval siblings</i>.</p>
<p>What does that mean? Well, for each source code line that executed any string evals, NYTProf first gathers the corresponding eval 'files' for that line (known as the 'siblings') into groups keyed by distinct source code.</p>
<p>Then, for each of those groups of siblings, NYTProf will 'merge' a group that shares the same source code and doesn't execute any string evals itself. Merging means to pick one sibling as the survivor and merge and delete all the data from the others into it.</p>
<p>If there are a large number of sibling groups then the data for all of them are merged into one regardless.</p>
<p>The report annotations will indicate when evals have been merged together.</p>
<p><i>Merging Anonymous Subroutines</i></p>
<p>Anonymous subroutines defined within string evals have names like this:</p>

<pre>        main::__ANON__[(eval 75)[/foo/bar.pm:42]:12]
</pre>
<p>That anonymous subroutine was defined on line 12 of the source code executed by the string eval on line 42 of <i>/foo/bar.pm</i>. That was the 75th string eval executed by the program.</p>
<p>Anonymous subroutines <i>defined on the same line of sibling evals that get</i> <i>merged</i> are also merged. That is, the profile information is merged into one and the others are discarded.</p>
<p><i>Timing</i></p>
<p>Care should be taken when interpreting the report annotations associated with a string eval statement. Normally the report annotations embedded into the source code related to timings from the <i>subroutine</i> profiler. This isn't (currently) true of annotations for string eval statements.</p>
<p>This makes a significant different if the eval defines any subroutines that get called <i>after</i> the eval has returned. Because the time shown for a string eval is based on the <i>statement</i> times it will include time spent executing statements within the subs defined by the eval.</p>
<p>In future NYTProf may involve the subroutine profiler in timings evals and so be able to avoid this issue.</p> <h3>Calls from XSUBs and Opcodes</h3>
<p>Calls record the current filename and line number of the perl code at the time the call was made. That's fine and accurate for calls from perl code. For calls that originate from C code however, such as an XSUB or an opcode, the filename and line number recorded are still those of the last <i>perl</i> statement executed.</p>
<p>For example, a line that calls an xsub will appear in reports to also have also called any subroutines that that xsub called. This can be construed as a feature.</p>
<p>As an extreme example, the first time a regular expression that uses character classes is executed on a unicode string you'll find profile data like this:</p>

<pre>      # spent 1ms within main::BEGIN@4 which was called
      #    once (1ms+0s) by main::CORE:subst at line 0
  4   s/ (?: [A-Z] | [\d] )+ (?= [\s] ) //x;
      # spent  38.8ms making 1 call to main::CORE:subst
      # spent  25.4ms making 2 calls to utf8::SWASHNEW, avg 12.7ms/call
      # spent  12.4ms making 1 call to utf8::AUTOLOAD
</pre> <h2>MAKING NYTPROF FASTER</h2>
<p>You can reduce the cost of profiling by adjusting some options. The trade-off is reduced detail and/or accuracy in reports.</p>
<p>If you don't need statement-level profiling then you can disable it via &quot;stmts=0&quot;. To further boost statement-level profiling performance try &quot;leave=0&quot; but note that <i>will</i> apportion timings for some kinds of statements less accurate).</p>
<p>If you don't need call stacks or flamegraph then disable it via calls=0. If you don't need subroutine profiling then you can disable it via &quot;subs=0&quot;. If you do need it but don't need timings for perl opcodes then set slowops=0.</p>
<p>Generally speaking, setting calls=0 and slowops=0 will give you a useful boost with the least loss of detail.</p>
<p>Another approach is to only enable NYTProf in the sections of code that interest you. See &quot;RUN-TIME CONTROL OF PROFILING&quot; for more details.</p>
<p>To speed up nytprofhtml try using the --minimal (-m) or --no-flame options.</p> <h2>REPORTS</h2>
<p>The Devel::NYTProf::Data module provides a low-level interface for loading the profile data.</p>
<p>The Devel::NYTProf::Reader module provides an interface for generating arbitrary reports. This means that you can implement your own output format in perl. (Though the module is in a state of flux and may be deprecated soon.)</p>
<p>Included in the bin directory of this distribution are some scripts which turn the raw profile data into more useful formats:</p> <h3>nytprofhtml</h3>
<p>Creates attractive, richly annotated, and fully cross-linked html reports (including statistics, source code and color highlighting). This is the main report generation tool for NYTProf.</p> <h3>nytprofcg</h3>
<p>Translates a profile into a format that can be loaded into KCachegrind &lt;http://kcachegrind.github.io/&gt;</p> <h3>nytprofcalls</h3>
<p>Reads a profile and processes the calls events it contains.</p> <h3>nytprofmerge</h3>
<p>Reads multiple profile data files and writes out a new file containing the merged profile data.</p> <h2>LIMITATIONS</h2> <h3>Threads and Multiplicity</h3>
<p>&quot;Devel::NYTProf&quot; is not currently thread safe or multiplicity safe. If you'd be interested in helping to fix that then please get in touch with us. Meanwhile, profiling is disabled when a thread is created, and NYTProf tries to ignore any activity from perl interpreters other than the first one that loaded it.</p> <h3>Coro</h3>
<p>The &quot;Devel::NYTProf&quot; subroutine profiler gets confused by the stack gymnastics performed by the Coro module and aborts. When profiling applications that use Coro you should disable the subroutine profiler using the &quot;subs=0&quot; option.</p> <h3>FCGI::Engine</h3>
<p>Using open('-|') in code running under FCGI::Engine causes a panic in nytprofcalls. See https://github.com/timbunce/devel-nytprof/issues/20 for more information.</p> <h3>For perl &lt; 5.8.8 it may change what <b>caller()</b> returns</h3>
<p>For example, the Readonly module croaks with &quot;Invalid tie&quot; when profiled with perl versions before 5.8.8. That's because Readonly explicitly checking for certain values from <b>caller()</b>. The NEXT module is also affected.</p> <h3>For perl &lt; 5.10.1 it can't see some implicit calls and callbacks</h3>
<p>For perl versions prior to 5.8.9 and 5.10.1, some implicit subroutine calls can't be seen by the <i>subroutine</i> profiler. Technically this affects calls made via the various perl &quot;call_*()&quot; internal APIs.</p>
<p>For example, BEGIN/CHECK/INIT/END blocks, the &quot;TIE&quot;<i>whatever</i> subroutine called by tie(), all calls made via operator overloading, and callbacks from XS code, are not seen.</p>
<p>The effect is that time in those subroutines is accumulated by the subs that triggered the call to them. So time spent in calls invoked by perl to handle overloading are accumulated by the subroutines that trigger overloading (so it is measured, but the cost is dispersed across possibly many calling locations).</p>
<p>Although the calls aren't seen by the subroutine profiler, the individual <i>statements</i> executed by the code in the called subs are profiled by the statement profiler.</p> <h3>#line directives</h3>
<p>The reporting code currently doesn't handle #line directives, but at least it warns about them. Patches welcome.</p> <h3>Freed values in @_ may be mutated</h3>
<p>Perl has a class of bugs related to the fact that values placed in the stack are not reference counted. Consider this example:</p>

<pre>  @a = (1..9);  sub s { undef @a; print $_ for @_ }  s(@a);
</pre>
<p>The &quot;undef @a&quot; frees the values that @_ refers to. Perl can sometimes detect when a freed value is accessed and treats it as an undef. However, if the freed value is assigned some new value then @_ is effectively corrupted.</p>
<p>NYTProf allocates new values while it's profiling, in order to record program activity, and so may appear to corrupt @_ in this (rare) situation. If this happens, NYTProf is simply exposing an existing problem in the code.</p> <h3>Lvalue subroutines aren't profiled when using use_db_sub=1</h3>
<p>Currently 'lvalue' subroutines (subs that can be assigned to, like foo() = 42) are not profiled when using use_db_sub=1.</p> <h2>CLOCKS</h2>
<p>Here we discuss the way NYTProf gets high-resolution timing information from your system and related issues.</p> <h3>POSIX Clocks</h3>
<p>These are the clocks that your system may support if it supports the POSIX clock_gettime() function. Other clock sources are listed in the &quot;Other Clocks&quot; section below.</p>
<p>The clock_gettime() interface allows clocks to return times to nanosecond precision. Of course few offer nanosecond <i>accuracy</i> but the extra precision helps reduce the cumulative error that naturally occurs when adding together many timings. When using these clocks NYTProf outputs timings as a count of 100 nanosecond ticks.</p>
<p><i>CLOCK_MONOTONIC</i></p>
<p>CLOCK_MONOTONIC represents the amount of time since an unspecified point in the past (typically system start-up time). It increments uniformly independent of adjustments to 'wallclock time'. NYTProf will use this clock by default, if available.</p>
<p><i>CLOCK_REALTIME</i></p>
<p>CLOCK_REALTIME is typically the system's main high resolution 'wall clock time' source. The same source as used for the <b>gettimeofday()</b> call used by most kinds of perl benchmarking and profiling tools.</p>
<p>The problem with real time is that it's far from simple. It tends to drift and then be reset to match 'reality', either sharply or by small adjustments (via the <b>adjtime()</b> system call).</p>
<p>Surprisingly, it can also go backwards, for reasons explained in http://preview.tinyurl.com/5wawnn so CLOCK_MONOTONIC is preferred.</p>
<p><i>CLOCK_VIRTUAL</i></p>
<p>CLOCK_VIRTUAL increments only when the CPU is running in user mode on behalf of the calling process.</p>
<p><i>CLOCK_PROF</i></p>
<p>CLOCK_PROF increments when the CPU is running in user <i>or</i> kernel mode.</p>
<p><i>CLOCK_PROCESS_CPUTIME_ID</i></p>
<p>CLOCK_PROCESS_CPUTIME_ID represents the amount of execution time of the process associated with the clock.</p>
<p><i>CLOCK_THREAD_CPUTIME_ID</i></p>
<p>CLOCK_THREAD_CPUTIME_ID represents the amount of execution time of the thread associated with the clock.</p>
<p><i>Finding Available POSIX Clocks</i></p>
<p>On unix-like systems you can find the CLOCK_* clocks available on you system using a command like:</p>

<pre>  grep -r 'define *CLOCK_' /usr/include
</pre>
<p>Look for a group that includes CLOCK_REALTIME. The integer values listed are the clock ids that you can use with the &quot;clock=N&quot; option.</p>
<p>A future version of NYTProf should be able to list the supported clocks.</p> <h3>Other Clocks</h3>
<p>This section lists other clock sources that NYTProf may use.</p>
<p>If your system doesn't support <b>clock_gettime()</b> then NYTProf will use <b>gettimeofday()</b>, or the nearest equivalent,</p>
<p><i>gettimeofday</i></p>
<p>This is the traditional high resolution time of day interface for most unix-like systems. With this clock NYTProf outputs timings as a count of 1 microsecond ticks.</p>
<p><i>mach_absolute_time</i></p>
<p>On Mac OS X the <b>mach_absolute_time()</b> function is used. With this clock NYTProf outputs timings as a count of 100 nanosecond ticks.</p>
<p><i>Time::HiRes</i></p>
<p>On systems which don't support other clocks, NYTProf falls back to using the Time::HiRes module. With this clock NYTProf outputs timings as a count of 1 microsecond ticks.</p> <h3>Clock References</h3>
<p>Relevant specifications and manual pages:</p>

<pre>  http://www.opengroup.org/onlinepubs/000095399/functions/clock_getres.html
  http://linux.die.net/man/3/clock_gettime
</pre>
<p>Why 'realtime' can appear to go backwards:</p>

<pre>  http://preview.tinyurl.com/5wawnn
</pre>
<p>The PostgreSQL pg_test_timing utility documentation has a good summary of timing issues:</p>

<pre>  http://www.postgresql.org/docs/9.2/static/pgtesttiming.html
</pre> <h2>CAVEATS</h2> <h3>SMP Systems</h3>
<p>On systems with multiple processors, which includes most modern machines, (from Linux docs though applicable to most SMP systems):</p>

<pre>  The CLOCK_PROCESS_CPUTIME_ID and CLOCK_THREAD_CPUTIME_ID clocks are realized on
  many platforms using timers from the CPUs (TSC on i386, AR.ITC on Itanium).
  These registers may differ between CPUs and as a consequence these clocks may
  return bogus results if a process is migrated to another CPU.
  If the CPUs in an SMP system have different clock sources then there is no way
  to maintain a correlation between the timer registers since each CPU will run
  at a slightly different frequency. If that is the case then
  clock_getcpuclockid(0) will return ENOENT to signify this condition. The two
  clocks will then only be useful if it can be ensured that a process stays on a
  certain CPU.
  The processors in an SMP system do not start all at exactly the same time and
  therefore the timer registers are typically running at an offset. Some
  architectures include code that attempts to limit these offsets on bootup.
  However, the code cannot guarantee to accurately tune the offsets. Glibc
  contains no provisions to deal with these offsets (unlike the Linux Kernel).
  Typically these offsets are small and therefore the effects may be negligible
  in most cases.
</pre>
<p>In summary, SMP systems are likely to give 'noisy' profiles. Setting a &quot;Processor Affinity&quot; may help.</p>
<p><i>Processor Affinity</i></p>
<p>Processor affinity is an aspect of task scheduling on SMP systems. &quot;Processor affinity takes advantage of the fact that some remnants of a process may remain in one processor's state (in particular, in its cache) from the last time the process ran, and so scheduling it to run on the same processor the next time could result in the process running more efficiently than if it were to run on another processor.&quot; (From http://en.wikipedia.org/wiki/Processor_affinity)</p>
<p>Setting an explicit processor affinity can avoid the problems described in &quot;SMP Systems&quot;.</p>
<p>Processor affinity can be set using the &quot;taskset&quot; command on Linux.</p>
<p>Note that processor affinity is inherited by child processes, so if the process you're profiling spawns cpu intensive sub processes then your process will be impacted by those more than it otherwise would.</p>
<p><i>Windows</i></p>
<p><b>THIS SECTION DOESN'T MATCH THE CODE</b></p>
<p>On Windows NYTProf uses Time::HiRes which uses the windows <b>QueryPerformanceCounter()</b> API with some extra logic to adjust for the current clock speed and try to resync the raw counter to wallclock time every so often (every 30 seconds or if the timer drifts by more than 0.5 of a seconds). This extra logic may lead to occasional spurious results.</p>
<p>(It would be great if someone could contribute a patch to NYTProf to use <b>QueryPerformanceCounter()</b> directly and avoid the overheads and resyncing behaviour of Time::HiRes.)</p> <h3>Virtual Machines</h3>
<p>I recommend you don't do performance profiling while running in a virtual machine. If you do you're likely to find inexplicable spikes of real-time appearing at unreasonable places in your code. You should pay less attention to the statement timings and rely more on the subroutine timings. They will still be noisy but less so than the statement times.</p>
<p>You could also try using the &quot;clock=N&quot; option to select a high-resolution <i>cpu-time</i> clock instead of a real-time one. That should be much less noisy, though you will lose visibility of wait-times due to network and disk I/O, for example.</p> <h2>BUGS</h2>
<p>Possibly. All complex software has bugs. Let me know if you find one.</p> <h2>SEE ALSO</h2>
<p>Screenshots of nytprofhtml v2.01 reports can be seen at &lt;http://timbunce.files.wordpress.com/2008/07/nytprof-perlcritic-index.png&gt; and &lt;http://timbunce.files.wordpress.com/2008/07/nytprof-perlcritic-all-perl-files.png&gt;. A writeup of the new features of NYTProf v2 can be found at &lt;http://blog.timbunce.org/2008/07/15/nytprof-v2-a-major-advance-in-perl-profilers/&gt; and the background story, explaining the &quot;why&quot;, can be found at &lt;http://blog.timbunce.org/2008/07/16/nytprof-v2-the-background-story/&gt;.</p>
<p>Mailing list and discussion at &lt;http://groups.google.com/group/develnytprof-dev&gt;</p>
<p>Blog posts &lt;http://blog.timbunce.org/tag/nytprof/&gt;</p>
<p>Public Github Repository and hacking instructions at &lt;https://github.com/timbunce/devel-nytprof/&gt;</p>
<p>nytprofhtml is a script included that produces html reports. nytprofcsv is another script included that produces plain text CSV reports.</p>
<p>Devel::NYTProf::Reader is the module that powers the report scripts. You might want to check this out if you plan to implement a custom report (though it's very likely to be deprecated in a future release).</p>
<p>Devel::NYTProf::ReadStream is the module that lets you read a profile data file as a stream of chunks of data.</p>
<p>Other tools:</p>
<p>DTrace &lt;https://speakerdeck.com/mrallen1/perl-dtrace-and-you&gt;</p> <h2>TROUBLESHOOTING</h2> <h3>&quot;Profile data incomplete, ...&quot; or &quot;Profile format error: ...&quot;</h3>
<p>This error message means the file doesn't contain all the expected data or the data has been corrupted in some way. That may be because it was truncated (perhaps the filesystem was full) or, more commonly, because the all the expected data hasn't been written.</p>
<p>NYTProf writes some important data to the data file when <i>finishing</i> profiling. If you read the file before the profiling has finished you'll get this error.</p>
<p>If the process being profiled is still running you'll need to wait until it exits cleanly (runs &quot;END&quot; blocks or &quot;finish_profile&quot; is called explicitly).</p>
<p>If the process being profiled has exited then it's likely that it met with a sudden and unnatural death that didn't give NYTProf a chance to finish the profile. If the sudden death was due to a signal, like SIGTERM, or a SIGINT from pressing Ctrl-C, then the &quot;sigexit=1&quot; option may help.</p>
<p>If the sudden death was due to calling POSIX::_exit($status) then you'll need to call &quot;finish_profile&quot; before calling &quot;POSIX::_exit&quot;.</p>
<p>You'll also get this error if the code trying to read the profile is itself being profiled. That's most likely to happen if you enable profiling via the &quot;PERL5OPT&quot; environment variable and have forgotten to unset it.</p>
<p>If you've encountered this error message, and you're sure you've understood the concerns described above, and you're sure they don't apply in your case, then please open an issue. Be sure to include sufficient information so I can see how you've addressed these likely causes.</p> <h3>Some source files don't have profile information</h3>
<p>This is usually due to NYTProf being initialized after some perl files have already been compiled.</p>
<p>If you can't alter the command line to add &quot;&quot;-d:NYTProf&quot;&quot; you could try using the &quot;PERL5OPT&quot; environment variable. See &quot;PROFILING&quot;.</p>
<p>You could also try using the &quot;use_db_sub=1&quot; option.</p> <h3>Eval ... has unknown invoking fid</h3>
<p>When using the statement profiler you may see a warning message like this:</p>

<pre>  Eval '(eval 2)' (fid 9, flags:viastmt,savesrc) has unknown invoking fid 10
</pre>
<p>Notice that the eval file id (fid 9 in this case) is lower than the file id that invoked the eval (fid 10 in this case). This is a known problem caused by the way perl works and how the profiler assigns and outputs the file ids. The invoking fid is known but gets assigned a fid and output after the fid for the eval, and that causes the warning when the file is read.</p> <h3>Warning: %d subroutine calls had negative time</h3>
<p>There are two likely causes for this: clock instability, or accumulated timing errors.</p>
<p>Clock instability, if present on your system, is most likely to be noticeable on very small/fast subroutines that are called very few times.</p>
<p>Accumulated timing errors can arise because the subroutine profiler uses floating point values (NVs) to store the times. They are most likely to be noticed on subroutines that are called a few times but which make a large number of calls to very fast subroutines (such as opcodes). In this case the accumulated time apparently spent making those calls can be greater than the time spent in the calling subroutine.</p>
<p>If you rerun nytprofhtml (etc.) with the &quot;trace=N&quot; option set &gt;0 you'll see trace messages like &quot;%s call has negative time: incl %fs, excl %fs&quot; for each affected subroutine.</p>
<p>Try profiling with the &quot;slowops=N&quot; option set to 0 to disable the profiling of opcodes. Since opcodes often execute in a few microseconds they are a common cause of this warning.</p>
<p>You could also try recompiling perl to use 'long doubles' for the NV floating point type (use Configure -Duselongdouble). If you try this please let me know. I'd also happily take a patch to use long doubles, if available, by default.</p> <h3>panic: buffer overflow ...</h3>
<p>You have unusually long subroutine names in your code. You'll need to rebuild Devel::NYTProf with the NYTP_MAX_SUB_NAME_LEN environment variable set to a value longer than the longest subroutine names in your code.</p> <h2>AUTHORS AND CONTRIBUTORS</h2>
<p><b>Tim Bunce</b> (&lt;http://blog.timbunce.org&gt;) leads the project and has done most of the development work thus far.</p>
<p><b>Nicholas Clark</b> contributed zip compression and &quot;nytprofmerge&quot;. <b>Chia-liang Kao</b> contributed &quot;nytprofcg&quot;. <b>Peter (Stig) Edwards</b> contributed the VMS port. <b>Jan Dubois</b> contributed the Windows port. <b>Gisle Aas</b> contributed the Devel::NYTProf::ReadStream module. <b>Steve Peters</b> contributed greater perl version portability and use of POSIX high-resolution clocks. Other contributors are noted in the Changes file.</p>
<p>Many thanks to <b>Adam Kaplan</b> who created &quot;NYTProf&quot; initially by forking &quot;Devel::FastProf&quot; adding reporting from &quot;Devel::Cover&quot; and a test suite.</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2008 by Adam Kaplan and The New York Times Company.
  Copyright (C) 2008-2016 by Tim Bunce, Ireland.
</pre>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p> <h3>Background</h3>
<p>Subroutine-level profilers:</p>

<pre>  Devel::DProf        | 1995-10-31 | ILYAZ
  Devel::AutoProfiler | 2002-04-07 | GSLONDON
  Devel::Profiler     | 2002-05-20 | SAMTREGAR
  Devel::Profile      | 2003-04-13 | JAW
  Devel::DProfLB      | 2006-05-11 | JAW
  Devel::WxProf       | 2008-04-14 | MKUTTER
</pre>
<p>Statement-level profilers:</p>

<pre>  Devel::SmallProf    | 1997-07-30 | ASHTED
  Devel::FastProf     | 2005-09-20 | SALVA
  Devel::NYTProf      | 2008-03-04 | AKAPLAN
  Devel::Profit       | 2008-05-19 | LBROCARD
</pre>
<p>Devel::NYTProf is a (now distant) fork of Devel::FastProf, which was itself an evolution of Devel::SmallProf.</p>
<p>Adam Kaplan forked Devel::FastProf and added html report generation (based on Devel::Cover) and a test suite - a tricky thing to do for a profiler. Meanwhile Tim Bunce had been extending Devel::FastProf to add novel per-sub and per-block timing, plus subroutine caller tracking.</p>
<p>When Devel::NYTProf was released Tim switched to working on Devel::NYTProf because the html report would be a good way to show the extra profile data, and the test suite made development much easier and safer.</p>
<p>Then Tim went a little crazy and added a slew of new features, in addition to per-sub and per-block timing and subroutine caller tracking. These included the 'opcode interception' method of profiling, ultra-fast and robust inclusive subroutine timing, doubling performance, plus major changes to html reporting to display all the extra profile call and timing data in richly annotated and cross-linked reports.</p>
<p>Steve Peters came on board along the way with patches for portability and to keep NYTProf working with the latest development perl versions. Nicholas Clark added zip compression, many optimizations, and &quot;nytprofmerge&quot;. Jan Dubois contributed Windows support.</p>
<p>Adam's work was sponsored by The New York Times Co. &lt;http://open.nytimes.com&gt;. Tim's work was partly sponsored by Shopzilla &lt;http://www.shopzilla.com&gt; during 2008 but hasn't been sponsored since then.</p>
<p>For the record, Tim has never worked for the New York Times nor has he received any kind of sponsorship or support from them in relation to NYTProf. The name of this module is simply result of the history outlined above, which can be summarised as: Adam forked an existing module when he added his enhancements and Tim didn't.</p>
