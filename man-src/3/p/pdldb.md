---
title: "PDLdb(3)"
name: "pdldb"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdldb/"
description: "PDLdb.pl – the perl debugger with PDL support"
---

<p>PDLdb.pl – the perl debugger with PDL support</p> <h2>SYNOPSIS</h2>
<pre><code>    export PERL5DB='BEGIN { require "PDLdb.pl" }'    # e.g., with sh/bash
    
    perl -d  your_Perl_script</code></pre><h2>DESCRIPTION</h2>
<p>&quot;PDLdb.pl&quot; is an enhanced version of the perl debugger which supports PDL::NiceSlice constructs. Set the PERL5DB environment variable as shown above and it will be loaded automatically by Perl when you invoke a script with &quot;perl -d&quot;. This documentation tries to outline the structure and services provided by &quot;PDLdb.pl&quot;, i.e., &quot;perl5db.pl&quot;, and to describe how you can use them.</p> <h2>GENERAL NOTES</h2>
<p>The debugger can look pretty forbidding to many Perl programmers. There are a number of reasons for this, many stemming out of the debugger's history.</p>
<p>When the debugger was first written, Perl didn't have a lot of its nicer features - no references, no lexical variables, no closures, no object-oriented programming. So a lot of the things one would normally have done using such features was done using global variables, globs and the local() operator in creative ways.</p>
<p>Some of these have survived into the current debugger; a few of the more interesting and still-useful idioms are noted in this section, along with notes on the comments themselves.</p> <h3>Why not use more lexicals?</h3>
<p>Experienced Perl programmers will note that the debugger code tends to use mostly package globals rather than lexically-scoped variables. This is done to allow a significant amount of control of the debugger from outside the debugger itself.</p>
<p>Unfortunately, though the variables are accessible, they're not well documented, so it's generally been a decision that hasn't made a lot of difference to most users. Where appropriate, comments have been added to make variables more accessible and usable, with the understanding that these <i>are</i> debugger internals, and are therefore subject to change. Future development should probably attempt to replace the globals with a well-defined API, but for now, the variables are what we've got.</p> <h3>Automated variable stacking via local()</h3>
<p>As you may recall from reading &quot;perlfunc&quot;, the local() operator makes a temporary copy of a variable in the current scope. When the scope ends, the old copy is restored. This is often used in the debugger to handle the automatic stacking of variables during recursive calls:</p>

<pre>     sub foo {
        local $some_global++;
        # Do some stuff, then ...
        return;
     }
</pre>
<p>What happens is that on entry to the subroutine, $some_global is localized, then altered. When the subroutine returns, Perl automatically undoes the localization, restoring the previous value. Voila, automatic stack management.</p>
<p>The debugger uses this trick a <i>lot</i>. Of particular note is &quot;DB::eval&quot;, which lets the debugger get control inside of &quot;eval&quot;'ed code. The debugger localizes a saved copy of $@ inside the subroutine, which allows it to keep $@ safe until it &quot;DB::eval&quot; returns, at which point the previous value of $@ is restored. This makes it simple (well, <i>simpler</i>) to keep track of $@ inside &quot;eval&quot;s which &quot;eval&quot; other &quot;eval's&quot;.</p>
<p>In any case, watch for this pattern. It occurs fairly often.</p> <h3>The &quot;^&quot; trick</h3>
<p>This is used to cleverly reverse the sense of a logical test depending on the value of an auxiliary variable. For instance, the debugger's &quot;S&quot; (search for subroutines by pattern) allows you to negate the pattern like this:</p>

<pre>   # Find all non-'foo' subs:
   S !/foo/
</pre>
<p>Boolean algebra states that the truth table for XOR looks like this:</p>
<ul> <li>0 ^ 0 = 0 <p>(! not present and no match) --&gt; false, don't print</p> </li> <li>0 ^ 1 = 1 <p>(! not present and matches) --&gt; true, print</p> </li> <li>1 ^ 0 = 1 <p>(! present and no match) --&gt; true, print</p> </li> <li>1 ^ 1 = 0 <p>(! present and matches) --&gt; false, don't print</p> </li>
</ul>
<p>As you can see, the first pair applies when &quot;!&quot; isn't supplied, and the second pair applies when it is. The XOR simply allows us to compact a more complicated if-then-elseif-else into a more elegant (but perhaps overly clever) single test. After all, it needed this explanation...</p> <h3>FLAGS, FLAGS, FLAGS</h3>
<p>There is a certain C programming legacy in the debugger. Some variables, such as $single, $trace, and $frame, have <i>magical</i> values composed of 1, 2, 4, etc. (powers of 2) OR'ed together. This allows several pieces of state to be stored independently in a single scalar.</p>
<p>A test like</p>

<pre>    if ($scalar &amp; 4) ...
</pre>
<p>is checking to see if the appropriate bit is on. Since each bit can be &quot;addressed&quot; independently in this way, $scalar is acting sort of like an array of bits. Obviously, since the contents of $scalar are just a bit-pattern, we can save and restore it easily (it will just look like a number).</p>
<p>The problem, is of course, that this tends to leave magic numbers scattered all over your program whenever a bit is set, cleared, or checked. So why do it?</p>
<ul> <li>First, doing an arithmetical or bitwise operation on a scalar is just about the fastest thing you can do in Perl: &quot;use constant&quot; actually creates a subroutine call, and array and hash lookups are much slower. Is this over-optimization at the expense of readability? Possibly, but the debugger accesses these variables a <i>lot</i>. Any rewrite of the code will probably have to benchmark alternate implementations and see which is the best balance of readability and speed, and then document how it actually works.</li> <li>Second, it's very easy to serialize a scalar number. This is done in the restart code; the debugger state variables are saved in %ENV and then restored when the debugger is restarted. Having them be just numbers makes this trivial.</li> <li>Third, some of these variables are being shared with the Perl core smack in the middle of the interpreter's execution loop. It's much faster for a C program (like the interpreter) to check a bit in a scalar than to access several different variables (or a Perl array).</li>
</ul> <h3>What are those &quot;XXX&quot; comments for?</h3>
<p>Any comment containing &quot;XXX&quot; means that the comment is either somewhat speculative - it's not exactly clear what a given variable or chunk of code is doing, or that it is incomplete - the basics may be clear, but the subtleties are not completely documented.</p>
<p>Send in a patch if you can clear up, fill out, or clarify an &quot;XXX&quot;.</p> <h2>DATA STRUCTURES MAINTAINED BY CORE</h2>
<p>There are a number of special data structures provided to the debugger by the Perl interpreter.</p>
<p>The array &quot;@{$main::{'_&lt;'.$filename}}&quot; (aliased locally to @dbline via glob assignment) contains the text from $filename, with each element corresponding to a single line of $filename.</p>
<p>The hash &quot;%{'_&lt;'.$filename}&quot; (aliased locally to %dbline via glob assignment) contains breakpoints and actions. The keys are line numbers; you can set individual values, but not the whole hash. The Perl interpreter uses this hash to determine where breakpoints have been set. Any true value is considered to be a breakpoint; &quot;perl5db.pl&quot; uses &quot;$break_condition\0$action&quot;. Values are magical in numeric context: 1 if the line is breakable, 0 if not.</p>
<p>The scalar &quot;${&quot;_&lt;$filename&quot;}&quot; simply contains the string &quot;_&lt;$filename&quot;. This is also the case for evaluated strings that contain subroutines, or which are currently being executed. The $filename for &quot;eval&quot;ed strings looks like &quot;(eval 34)&quot; or &quot;(re_eval 19)&quot;.</p> <h2>DEBUGGER STARTUP</h2>
<p>When &quot;perl5db.pl&quot; starts, it reads an rcfile (&quot;perl5db.ini&quot; for non-interactive sessions, &quot;.perldb&quot; for interactive ones) that can set a number of options. In addition, this file may define a subroutine &amp;afterinit that will be executed (in the debugger's context) after the debugger has initialized itself.</p>
<p>Next, it checks the &quot;PERLDB_OPTS&quot; environment variable and treats its contents as the argument of a &quot;o&quot; command in the debugger.</p> <h3>STARTUP-ONLY OPTIONS</h3>
<p>The following options can only be specified at startup. To set them in your rcfile, add a call to &amp;parse_options(&quot;optionName=new_value&quot;).</p>
<ul> <li>TTY <p>the TTY to use for debugging i/o.</p> </li> <li>noTTY <p>if set, goes in NonStop mode. On interrupt, if TTY is not set, uses the value of noTTY or <i>$HOME</i><i>/.perldbtty$$</i> to find TTY using Term::Rendezvous. Current variant is to have the name of TTY in this file.</p> </li> <li>ReadLine <p>if false, a dummy ReadLine is used, so you can debug ReadLine applications.</p> </li> <li>NonStop <p>if true, no i/o is performed until interrupt.</p> </li> <li>LineInfo <p>file or pipe to print line number info to. If it is a pipe, a short &quot;emacs like&quot; message is used.</p> </li> <li>RemotePort <p>host:port to connect to on remote host for remote debugging.</p> </li> <li>HistFile <p>file to store session history to. There is no default and so no history file is written unless this variable is explicitly set.</p> </li> <li>HistSize <p>number of commands to store to the file specified in &quot;HistFile&quot;. Default is 100.</p> </li>
</ul>
<p><i>SAMPLE RCFILE</i></p>

<pre> &amp;parse_options(&quot;NonStop=1 LineInfo=db.out&quot;);
  sub afterinit { $trace = 1; }
</pre>
<p>The script will run without human intervention, putting trace information into &quot;db.out&quot;. (If you interrupt it, you had better reset &quot;LineInfo&quot; to something <i>interactive</i>!)</p> <h2>INTERNALS DESCRIPTION</h2> <h3>DEBUGGER INTERFACE VARIABLES</h3>
<p>Perl supplies the values for %sub. It effectively inserts a &quot;&amp;DB::DB();&quot; in front of each place that can have a breakpoint. At each subroutine call, it calls &amp;DB::sub with $DB::sub set to the called subroutine. It also inserts a &quot;BEGIN {require 'perl5db.pl'}&quot; before the first line.</p>
<p>After each &quot;require&quot;d file is compiled, but before it is executed, a call to &amp;DB::postponed($main::{'_&lt;'.$filename}) is done. $filename is the expanded name of the &quot;require&quot;d file (as found via %INC).</p>
<p><i>IMPORTANT INTERNAL VARIABLES</i></p>
<p>$CreateTTY</p>
<p>Used to control when the debugger will attempt to acquire another TTY to be used for input.</p>
<ul> <li>1 - on fork()</li> <li>2 - debugger is started inside debugger</li> <li>4 - on startup</li>
</ul>
<p>$doret</p>
<p>The value -2 indicates that no return value should be printed. Any other positive value causes &quot;DB::sub&quot; to print return values.</p>
<p>$evalarg</p>
<p>The item to be eval'ed by &quot;DB::eval&quot;. Used to prevent messing with the current contents of @_ when &quot;DB::eval&quot; is called.</p>
<p>$frame</p>
<p>Determines what messages (if any) will get printed when a subroutine (or eval) is entered or exited.</p>
<ul> <li>0 - No enter/exit messages</li> <li>1 - Print <i>entering</i> messages on subroutine entry</li> <li>2 - Adds exit messages on subroutine exit. If no other flag is on, acts like 1+2.</li> <li>4 - Extended messages: &quot;&lt;in|out&gt; <i>context</i>=<i>fully-qualified sub name</i> from <i>file</i>:<i>line</i>&quot;. If no other flag is on, acts like 1+4.</li> <li>8 - Adds parameter information to messages, and overloaded stringify and tied FETCH is enabled on the printed arguments. Ignored if 4 is not on.</li> <li>16 - Adds &quot;<i>context</i> return from <i>subname</i>: <i>value</i>&quot; messages on subroutine/eval exit. Ignored if 4 is is not on.</li>
</ul>
<p>To get everything, use &quot;$frame=30&quot; (or &quot;o f=30&quot; as a debugger command). The debugger internally juggles the value of $frame during execution to protect external modules that the debugger uses from getting traced.</p>
<p>$level</p>
<p>Tracks current debugger nesting level. Used to figure out how many &quot;&lt;&gt;&quot; pairs to surround the line number with when the debugger outputs a prompt. Also used to help determine if the program has finished during command parsing.</p>
<p>$onetimeDump</p>
<p>Controls what (if anything) DB::eval() will print after evaluating an expression.</p>
<ul> <li>&quot;undef&quot; - don't print anything</li> <li>&quot;dump&quot; - use &quot;dumpvar.pl&quot; to display the value returned</li> <li>&quot;methods&quot; - print the methods callable on the first item returned</li>
</ul>
<p>$onetimeDumpDepth</p>
<p>Controls how far down &quot;dumpvar.pl&quot; will go before printing &quot;...&quot; while dumping a structure. Numeric. If &quot;undef&quot;, print all levels.</p>
<p>$signal</p>
<p>Used to track whether or not an &quot;INT&quot; signal has been detected. DB::DB(), which is called before every statement, checks this and puts the user into command mode if it finds $signal set to a true value.</p>
<p>$single</p>
<p>Controls behavior during single-stepping. Stacked in @stack on entry to each subroutine; popped again at the end of each subroutine.</p>
<ul> <li>0 - run continuously.</li> <li>1 - single-step, go into subs. The &quot;s&quot; command.</li> <li>2 - single-step, don't go into subs. The &quot;n&quot; command.</li> <li>4 - print current sub depth (turned on to force this when &quot;too much recursion&quot; occurs.</li>
</ul>
<p>$trace</p>
<p>Controls the output of trace information.</p>
<ul> <li>1 - The &quot;t&quot; command was entered to turn on tracing (every line executed is printed)</li> <li>2 - watch expressions are active</li> <li>4 - user defined a watchfunction() in afterinit()</li>
</ul>
<p>$slave_editor</p>
<p>1 if &quot;LINEINFO&quot; was directed to a pipe; 0 otherwise.</p>
<p>@cmdfhs</p>
<p>Stack of filehandles that DB::readline() will read commands from. Manipulated by the debugger's &quot;source&quot; command and DB::readline() itself.</p>
<p>@dbline</p>
<p>Local alias to the magical line array, &quot;@{$main::{'_&lt;'.$filename}}&quot; , supplied by the Perl interpreter to the debugger. Contains the source.</p>
<p>@old_watch</p>
<p>Previous values of watch expressions. First set when the expression is entered; reset whenever the watch expression changes.</p>
<p>@saved</p>
<p>Saves important globals ($@, $!, $^E, $,, $/, &quot;$\&quot;, $^W) so that the debugger can substitute safe values while it's running, and restore them when it returns control.</p>
<p>@stack</p>
<p>Saves the current value of $single on entry to a subroutine. Manipulated by the &quot;c&quot; command to turn off tracing in all subs above the current one.</p>
<p>@to_watch</p>
<p>The 'watch' expressions: to be evaluated before each line is executed.</p>
<p>@typeahead</p>
<p>The typeahead buffer, used by &quot;DB::readline&quot;.</p>
<p>%alias</p>
<p>Command aliases. Stored as character strings to be substituted for a command entered.</p>
<p>%break_on_load</p>
<p>Keys are file names, values are 1 (break when this file is loaded) or undef (don't break when it is loaded).</p>
<p>%dbline</p>
<p>Keys are line numbers, values are &quot;condition\0action&quot;. If used in numeric context, values are 0 if not breakable, 1 if breakable, no matter what is in the actual hash entry.</p>
<p>%had_breakpoints</p>
<p>Keys are file names; values are bitfields:</p>
<ul> <li>1 - file has a breakpoint in it.</li> <li>2 - file has an action in it.</li>
</ul>
<p>A zero or undefined value means this file has neither.</p>
<p>%option</p>
<p>Stores the debugger options. These are character string values.</p>
<p>%postponed</p>
<p>Saves breakpoints for code that hasn't been compiled yet. Keys are subroutine names, values are:</p>
<ul> <li>&quot;compile&quot; - break when this sub is compiled</li> <li>&quot;break +0 if &lt;condition&gt;&quot; - break (conditionally) at the start of this routine. The condition will be '1' if no condition was specified.</li>
</ul>
<p>%postponed_file</p>
<p>This hash keeps track of breakpoints that need to be set for files that have not yet been compiled. Keys are filenames; values are references to hashes. Each of these hashes is keyed by line number, and its values are breakpoint definitions (&quot;condition\0action&quot;).</p> <h2>DEBUGGER INITIALIZATION</h2>
<p>The debugger's initialization actually jumps all over the place inside this package. This is because there are several BEGIN blocks (which of course execute immediately) spread through the code. Why is that?</p>
<p>The debugger needs to be able to change some things and set some things up before the debugger code is compiled; most notably, the $deep variable that &quot;DB::sub&quot; uses to tell when a program has recursed deeply. In addition, the debugger has to turn off warnings while the debugger code is compiled, but then restore them to their original setting before the program being debugged begins executing.</p>
<p>The first &quot;BEGIN&quot; block simply turns off warnings by saving the current setting of $^W and then setting it to zero. The second one initializes the debugger variables that are needed before the debugger begins executing. The third one puts $^X back to its former value.</p>
<p>We'll detail the second &quot;BEGIN&quot; block later; just remember that if you need to initialize something before the debugger starts really executing, that's where it has to go.</p> <h2>DEBUGGER ROUTINES</h2> <h3>DB::eval()</h3>
<p>This function replaces straight eval() inside the debugger; it simplifies the process of evaluating code in the user's context.</p>
<p>The code to be evaluated is passed via the package global variable $DB::evalarg; this is done to avoid fiddling with the contents of @_.</p>
<p>Before we do the eval(), we preserve the current settings of $trace, $single, $^D and $usercontext. The latter contains the preserved values of $@, $!, $^E, $,, $/, &quot;$\&quot;, $^W and the user's current package, grabbed when &quot;DB::DB&quot; got control. This causes the proper context to be used when the eval is actually done. Afterward, we restore $trace, $single, and $^D.</p>
<p>Next we need to handle $@ without getting confused. We save $@ in a local lexical, localize $saved[0] (which is where save() will put $@), and then call save() to capture $@, $!, $^E, $,, $/, &quot;$\&quot;, and $^W) and set $,, $/, &quot;$\&quot;, and $^W to values considered sane by the debugger. If there was an eval() error, we print it on the debugger's output. If $onetimedump is defined, we call &quot;dumpit&quot; if it's set to 'dump', or &quot;methods&quot; if it's set to 'methods'. Setting it to something else causes the debugger to do the eval but not print the result - handy if you want to do something else with it (the &quot;watch expressions&quot; code does this to get the value of the watch expression but not show it unless it matters).</p>
<p>In any case, we then return the list of output from &quot;eval&quot; to the caller, and unwinding restores the former version of $@ in @saved as well (the localization of $saved[0] goes away at the end of this scope).</p>
<p><i>Parameters and variables influencing execution of </i><b><i>DB::eval()</i></b></p>
<p>&quot;DB::eval&quot; isn't parameterized in the standard way; this is to keep the debugger's calls to DB::eval() from mucking with @_, among other things. The variables listed below influence DB::eval()'s execution directly.</p>
<dl> 
<dt>$evalarg - the thing to actually be eval'ed</dt> 
 
<dt>$trace - Current state of execution tracing</dt> 
 
<dt>$single - Current state of single-stepping</dt> 
 
<dt>$onetimeDump - what is to be displayed after the evaluation</dt> 
 
<dt>$onetimeDumpDepth - how deep dumpit() should go when dumping results</dt> 

</dl>
<p>The following variables are altered by DB::eval() during its execution. They are &quot;stacked&quot; via local(), enabling recursive calls to DB::eval().</p>
<dl> 
<dt>@res - used to capture output from actual &quot;eval&quot;.</dt> 
 
<dt>$otrace - saved value of $trace.</dt> 
 
<dt>$osingle - saved value of $single.</dt> 
 
<dt>$od - saved value of $^D.</dt> 
 
<dt>$saved[0] - saved value of $@.</dt> 
 
<dt>$\ - for output of $@ if there is an evaluation error.</dt> 

</dl>
<p><i>The problem of lexicals</i></p>
<p>The context of DB::eval() presents us with some problems. Obviously, we want to be 'sandboxed' away from the debugger's internals when we do the eval, but we need some way to control how punctuation variables and debugger globals are used.</p>
<p>We can't use local, because the code inside &quot;DB::eval&quot; can see localized variables; and we can't use &quot;my&quot; either for the same reason. The code in this routine compromises and uses &quot;my&quot;.</p>
<p>After this routine is over, we don't have user code executing in the debugger's context, so we can use &quot;my&quot; freely.</p> <h2>DEBUGGER INITIALIZATION</h2>
<p>The debugger starts up in phases.</p> <h3>BASIC SETUP</h3>
<p>First, it initializes the environment it wants to run in: turning off warnings during its own compilation, defining variables which it will need to avoid warnings later, setting itself up to not exit when the program terminates, and defaulting to printing return values for the &quot;r&quot; command.</p> <h3>THREADS SUPPORT</h3>
<p>If we are running under a threaded Perl, we require threads and threads::shared if the environment variable &quot;PERL5DB_THREADED&quot; is set, to enable proper threaded debugger control. &quot;-dt&quot; can also be used to set this.</p>
<p>Each new thread will be announced and the debugger prompt will always inform you of each new thread created. It will also indicate the thread id in which we are currently running within the prompt like this:</p>

<pre>        [tid] DB&lt;$i&gt;
</pre>
<p>Where &quot;[tid]&quot; is an integer thread id and $i is the familiar debugger command prompt. The prompt will show: &quot;[0]&quot; when running under threads, but not actually in a thread. &quot;[tid]&quot; is consistent with &quot;gdb&quot; usage.</p>
<p>While running under threads, when you set or delete a breakpoint (etc.), this will apply to all threads, not just the currently running one. When you are in a currently executing thread, you will stay there until it completes. With the current implementation it is not currently possible to hop from one thread to another.</p>
<p>The &quot;e&quot; and &quot;E&quot; commands are currently fairly minimal - see &quot;h e&quot; and &quot;h E&quot;.</p>
<p>Note that threading support was built into the debugger as of Perl version 5.8.6 and debugger version 1.2.8.</p> <h2>OPTION PROCESSING</h2>
<p>The debugger's options are actually spread out over the debugger itself and &quot;dumpvar.pl&quot;; some of these are variables to be set, while others are subs to be called with a value. To try to make this a little easier to manage, the debugger uses a few data structures to define what options are legal and how they are to be processed.</p>
<p>First, the @options array defines the <i>names</i> of all the options that are to be accepted.</p>
<p>Second, &quot;optionVars&quot; lists the variables that each option uses to save its state.</p>
<p>Third, %optionAction defines the subroutine to be called to process each option.</p>
<p>Last, the %optionRequire notes modules that must be &quot;require&quot;d if an option is used.</p>
<p>There are a number of initialization-related variables which can be set by putting code to set them in a BEGIN block in the &quot;PERL5DB&quot; environment variable. These are:</p>
<dl> 
<dt>$rl - readline control XXX needs more explanation</dt> 
 
<dt>$warnLevel - whether or not debugger takes over warning handling</dt> 
 
<dt>$dieLevel - whether or not debugger takes over die handling</dt> 
 
<dt>$signalLevel - whether or not debugger takes over signal handling</dt> 
 
<dt>$pre - preprompt actions (array reference)</dt> 
 
<dt>$post - postprompt actions (array reference)</dt> 
 
<dt>$pretype</dt> 
 
<dt>$CreateTTY - whether or not to create a new TTY for this debugger</dt> 
 
<dt>$CommandSet - which command set to use (defaults to new, documented set)</dt> 

</dl>
<p>The default &quot;die&quot;, &quot;warn&quot;, and &quot;signal&quot; handlers are set up.</p>
<p>The pager to be used is needed next. We try to get it from the environment first. If it's not defined there, we try to find it in the Perl &quot;Config.pm&quot;. If it's not there, we default to &quot;more&quot;. We then call the pager() function to save the pager name.</p>
<p>We set up the command to be used to access the man pages, the command recall character (&quot;!&quot; unless otherwise defined) and the shell escape character (&quot;!&quot; unless otherwise defined). Yes, these do conflict, and neither works in the debugger at the moment.</p>
<p>We then set up the gigantic string containing the debugger help. We also set the limit on the number of arguments we'll display during a trace.</p> <h3>SETTING UP THE DEBUGGER GREETING</h3>
<p>The debugger <i>greeting</i> helps to inform the user how many debuggers are running, and whether the current debugger is the primary or a child.</p>
<p>If we are the primary, we just hang onto our pid so we'll have it when or if we start a child debugger. If we are a child, we'll set things up so we'll have a unique greeting and so the parent will give us our own TTY later.</p>
<p>We save the current contents of the &quot;PERLDB_PIDS&quot; environment variable because we mess around with it. We'll also need to hang onto it because we'll need it if we restart.</p>
<p>Child debuggers make a label out of the current PID structure recorded in PERLDB_PIDS plus the new PID. They also mark themselves as not having a TTY yet so the parent will give them one later via resetterm().</p> <h3>READING THE RC FILE</h3>
<p>The debugger will read a file of initialization options if supplied. If running interactively, this is &quot;.perldb&quot;; if not, it's &quot;perldb.ini&quot;.</p>
<p>The debugger does a safety test of the file to be read. It must be owned either by the current user or root, and must only be writable by the owner.</p>
<p>The last thing we do during initialization is determine which subroutine is to be used to obtain a new terminal when a new debugger is started. Right now, the debugger only handles X Windows, OS/2, and Mac OS X (darwin).</p> <h3>RESTART PROCESSING</h3>
<p>This section handles the restart command. When the &quot;R&quot; command is invoked, it tries to capture all of the state it can into environment variables, and then sets &quot;PERLDB_RESTART&quot;. When we start executing again, we check to see if &quot;PERLDB_RESTART&quot; is there; if so, we reload all the information that the R command stuffed into the environment variables.</p>

<pre>  PERLDB_RESTART   - flag only, contains no restart data itself.       
  PERLDB_HIST      - command history, if it's available
  PERLDB_ON_LOAD   - breakpoints set by the rc file
  PERLDB_POSTPONE  - subs that have been loaded/not executed, and have actions
  PERLDB_VISITED   - files that had breakpoints
  PERLDB_FILE_...  - breakpoints for a file
  PERLDB_OPT       - active options
  PERLDB_INC       - the original @INC
  PERLDB_PRETYPE   - preprompt debugger actions
  PERLDB_PRE       - preprompt Perl code
  PERLDB_POST      - post-prompt Perl code
  PERLDB_TYPEAHEAD - typeahead captured by readline()
</pre>
<p>We chug through all these variables and plug the values saved in them back into the appropriate spots in the debugger.</p> <h3>SETTING UP THE TERMINAL</h3>
<p>Now, we'll decide how the debugger is going to interact with the user. If there's no TTY, we set the debugger to run non-stop; there's not going to be anyone there to enter commands.</p>
<p>If there is a TTY, we have to determine who it belongs to before we can proceed. If this is a slave editor or graphical debugger (denoted by the first command-line switch being '-emacs'), we shift this off and set $rl to 0 (XXX ostensibly to do straight reads).</p>
<p>We then determine what the console should be on various systems:</p>
<ul> <li>Cygwin - We use &quot;stdin&quot; instead of a separate device.</li> <li>Unix - use &quot;/dev/tty&quot;.</li> <li>Windows or MSDOS - use &quot;con&quot;.</li> <li>MacOS - use &quot;Dev:Console:Perl Debug&quot; if this is the MPW version; &quot;Dev: Console&quot; if not. <p>Note that Mac OS X returns &quot;darwin&quot;, not &quot;MacOS&quot;. Also note that the debugger doesn't do anything special for &quot;darwin&quot;. Maybe it should.</p> </li> <li>VMS - use &quot;sys$command&quot;.</li>
</ul>
<p>Several other systems don't use a specific console. We &quot;undef $console&quot; for those (Windows using a slave editor/graphical debugger, NetWare, OS/2 with a slave editor, Epoc).</p>
<p>If there is a TTY hanging around from a parent, we use that as the console.</p> <h3>SOCKET HANDLING</h3>
<p>The debugger is capable of opening a socket and carrying out a debugging session over the socket.</p>
<p>If &quot;RemotePort&quot; was defined in the options, the debugger assumes that it should try to start a debugging session on that port. It builds the socket and then tries to connect the input and output filehandles to it.</p>
<p>If no &quot;RemotePort&quot; was defined, and we want to create a TTY on startup, this is probably a situation where multiple debuggers are running (for example, a backticked command that starts up another debugger). We create a new IN and OUT filehandle, and do the necessary mojo to create a new TTY if we know how and if we can.</p>
<p>To finish initialization, we show the debugger greeting, and then call the afterinit() subroutine if there is one.</p> <h2>SUBROUTINES</h2> <h3>DB</h3>
<p>This gigantic subroutine is the heart of the debugger. Called before every statement, its job is to determine if a breakpoint has been reached, and stop if so; read commands from the user, parse them, and execute them, and hen send execution off to the next statement.</p>
<p>Note that the order in which the commands are processed is very important; some commands earlier in the loop will actually alter the $cmd variable to create other commands to be executed later. This is all highly <i>optimized</i> but can be confusing. Check the comments for each &quot;$cmd ... &amp;&amp; do {}&quot; to see what's happening in any given command.</p> <h3>watchfunction()</h3>
<p>watchfunction() is a function that can be defined by the user; it is a function which will be run on each entry to &quot;DB::DB&quot;; it gets the current package, filename, and line as its parameters.</p>
<p>The watchfunction can do anything it likes; it is executing in the debugger's context, so it has access to all of the debugger's internal data structures and functions.</p>
<p>watchfunction() can control the debugger's actions. Any of the following will cause the debugger to return control to the user's program after watchfunction() executes:</p>
<ul> <li>Returning a false value from the watchfunction() itself.</li> <li>Altering $single to a false value.</li> <li>Altering $signal to a false value.</li> <li>Turning off the 4 bit in $trace (this also disables the check for watchfunction(). This can be done with  <pre>    $trace &amp;= ~4;
    </pre> </li>
</ul> <h3>GETTING READY TO EXECUTE COMMANDS</h3>
<p>The debugger decides to take control if single-step mode is on, the &quot;t&quot; command was entered, or the user generated a signal. If the program has fallen off the end, we set things up so that entering further commands won't cause trouble, and we say that the program is over.</p>
<p>Special check: if we're in package &quot;DB::fake&quot;, we've gone through the &quot;END&quot; block at least once. We set up everything so that we can continue to enter commands and have a valid context to be in.</p>
<p>If the program hasn't finished executing, we scan forward to the next executable line, print that out, build the prompt from the file and line number information, and print that.</p>
<p>If there's an action to be executed for the line we stopped at, execute it. If there are any preprompt actions, execute those as well.</p> <h3>WHERE ARE WE?</h3>
<p>XXX Relocate this section?</p>
<p>The debugger normally shows the line corresponding to the current line of execution. Sometimes, though, we want to see the next line, or to move elsewhere in the file. This is done via the $incr, $start, and $max variables.</p>
<p>$incr controls by how many lines the <i>current</i> line should move forward after a command is executed. If set to -1, this indicates that the <i>current</i> line shouldn't change.</p>
<p>$start is the <i>current</i> line. It is used for things like knowing where to move forwards or backwards from when doing an &quot;L&quot; or &quot;-&quot; command.</p>
<p>$max tells the debugger where the last line of the current file is. It's used to terminate loops most often.</p> <h3>THE COMMAND LOOP</h3>
<p>Most of &quot;DB::DB&quot; is actually a command parsing and dispatch loop. It comes in two parts:</p>
<ul> <li>The outer part of the loop, starting at the &quot;CMD&quot; label. This loop reads a command and then executes it.</li> <li>The inner part of the loop, starting at the &quot;PIPE&quot; label. This part is wholly contained inside the &quot;CMD&quot; block and only executes a command. Used to handle commands running inside a pager.</li>
</ul>
<p>So why have two labels to restart the loop? Because sometimes, it's easier to have a command <i>generate</i> another command and then re-execute the loop to do the new command. This is faster, but perhaps a bit more convoluted.</p>
<p>The null command</p>
<p>A newline entered by itself means <i>re-execute the last command</i>. We grab the command out of $laststep (where it was recorded previously), and copy it back into $cmd to be executed below. If there wasn't any previous command, we'll do nothing below (no command will match). If there was, we also save it in the command history and fall through to allow the command parsing to pick it up.</p>
<p><i>COMMAND ALIASES</i></p>
<p>The debugger can create aliases for commands (these are stored in the %alias hash). Before a command is executed, the command loop looks it up in the alias hash and substitutes the contents of the alias for the command, completely replacing it.</p>
<p><i>MAIN-LINE COMMANDS</i></p>
<p>All of these commands work up to and after the program being debugged has terminated.</p>
<p>&quot;q&quot; - quit</p>
<p>Quit the debugger. This entails setting the $fall_off_end flag, so we don't try to execute further, cleaning any restart-related stuff out of the environment, and executing with the last value of $?.</p>
<p>&quot;t&quot; - trace</p>
<p>Turn tracing on or off. Inverts the appropriate bit in $trace (q.v.).</p>
<p>&quot;S&quot; - list subroutines matching/not matching a pattern</p>
<p>Walks through %sub, checking to see whether or not to print the name.</p>
<p>&quot;X&quot; - list variables in current package</p>
<p>Since the &quot;V&quot; command actually processes this, just change this to the appropriate &quot;V&quot; command and fall through.</p>
<p>&quot;V&quot; - list variables</p>
<p>Uses &quot;dumpvar.pl&quot; to dump out the current values for selected variables.</p>
<p>&quot;x&quot; - evaluate and print an expression</p>
<p>Hands the expression off to &quot;DB::eval&quot;, setting it up to print the value via &quot;dumpvar.pl&quot; instead of just printing it directly.</p>
<p>&quot;m&quot; - print methods</p>
<p>Just uses &quot;DB::methods&quot; to determine what methods are available.</p>
<p>&quot;f&quot; - switch files</p>
<p>&quot;.&quot; - return to last-executed line.</p>
<p>We set $incr to -1 to indicate that the debugger shouldn't move ahead, and then we look up the line in the magical %dbline hash.</p>
<p>&quot;-&quot; - back one window</p>
<p>We change $start to be one window back; if we go back past the first line, we set it to be the first line. We ser $incr to put us back at the currently-executing line, and then put a &quot;l $start +&quot; (list one window from $start) in $cmd to be executed later.</p>
<p><i>PRE-580 COMMANDS VS. NEW COMMANDS: </i><i>&quot;a, A, b, B, h, l, L, M, o, O, P, v, w, W, &lt;, &lt;&lt;, {, {{&quot;</i></p>
<p>In Perl 5.8.0, a realignment of the commands was done to fix up a number of problems, most notably that the default case of several commands destroying the user's work in setting watchpoints, actions, etc. We wanted, however, to retain the old commands for those who were used to using them or who preferred them. At this point, we check for the new commands and call &quot;cmd_wrapper&quot; to deal with them instead of processing them in-line.</p>
<p>&quot;y&quot; - List lexicals in higher scope</p>
<p>Uses &quot;PadWalker&quot; to find the lexicals supplied as arguments in a scope above the current one and then displays then using &quot;dumpvar.pl&quot;.</p>
<p><i>COMMANDS NOT WORKING AFTER PROGRAM ENDS</i></p>
<p>All of the commands below this point don't work after the program being debugged has ended. All of them check to see if the program has ended; this allows the commands to be relocated without worrying about a 'line of demarcation' above which commands can be entered anytime, and below which they can't.</p>
<p>&quot;n&quot; - single step, but don't trace down into subs</p>
<p>Done by setting $single to 2, which forces subs to execute straight through when entered (see &quot;DB::sub&quot;). We also save the &quot;n&quot; command in $laststep, so a null command knows what to re-execute.</p>
<p>&quot;s&quot; - single-step, entering subs</p>
<p>Sets $single to 1, which causes &quot;DB::sub&quot; to continue tracing inside subs. Also saves &quot;s&quot; as $lastcmd.</p>
<p>&quot;c&quot; - run continuously, setting an optional breakpoint</p>
<p>Most of the code for this command is taken up with locating the optional breakpoint, which is either a subroutine name or a line number. We set the appropriate one-time-break in @dbline and then turn off single-stepping in this and all call levels above this one.</p>
<p>&quot;r&quot; - return from a subroutine</p>
<p>For &quot;r&quot; to work properly, the debugger has to stop execution again immediately after the return is executed. This is done by forcing single-stepping to be on in the call level above the current one. If we are printing return values when a &quot;r&quot; is executed, set $doret appropriately, and force us out of the command loop.</p>
<p>&quot;T&quot; - stack trace</p>
<p>Just calls &quot;DB::print_trace&quot;.</p>
<p>&quot;w&quot; - List window around current line.</p>
<p>Just calls &quot;DB::cmd_w&quot;.</p>
<p>&quot;W&quot; - watch-expression processing.</p>
<p>Just calls &quot;DB::cmd_W&quot;.</p>
<p>&quot;/&quot; - search forward for a string in the source</p>
<p>We take the argument and treat it as a pattern. If it turns out to be a bad one, we return the error we got from trying to &quot;eval&quot; it and exit. If not, we create some code to do the search and &quot;eval&quot; it so it can't mess us up.</p>
<p>&quot;?&quot; - search backward for a string in the source</p>
<p>Same as for &quot;/&quot;, except the loop runs backwards.</p>
<p>$rc - Recall command</p>
<p>Manages the commands in @hist (which is created if &quot;Term::ReadLine&quot; reports that the terminal supports history). It find the the command required, puts it into $cmd, and redoes the loop to execute it.</p>
<p>&quot;$sh$sh&quot; - system() command</p>
<p>Calls the DB::system() to handle the command. This keeps the &quot;STDIN&quot; and &quot;STDOUT&quot; from getting messed up.</p>
<p>&quot;$rc <i>pattern</i> $rc&quot; - Search command history</p>
<p>Another command to manipulate @hist: this one searches it with a pattern. If a command is found, it is placed in $cmd and executed via &quot;redo&quot;.</p>
<p>$sh - Invoke a shell</p>
<p>Uses &quot;DB::system&quot; to invoke a shell.</p>
<p>&quot;$sh <i>command</i>&quot; - Force execution of a command in a shell</p>
<p>Like the above, but the command is passed to the shell. Again, we use &quot;DB::system&quot; to avoid problems with &quot;STDIN&quot; and &quot;STDOUT&quot;.</p>
<p>&quot;H&quot; - display commands in history</p>
<p>Prints the contents of @hist (if any).</p>
<p>&quot;man, doc, perldoc&quot; - look up documentation</p>
<p>Just calls runman() to print the appropriate document.</p>
<p>&quot;p&quot; - print</p>
<p>Builds a &quot;print EXPR&quot; expression in the $cmd; this will get executed at the bottom of the loop.</p>
<p>&quot;=&quot; - define command alias</p>
<p>Manipulates %alias to add or list command aliases.</p>
<p>&quot;source&quot; - read commands from a file.</p>
<p>Opens a lexical filehandle and stacks it on @cmdfhs; &quot;DB::readline&quot; will pick it up.</p>
<p>&quot;save&quot; - send current history to a file</p>
<p>Takes the complete history, (not the shrunken version you see with &quot;H&quot;), and saves it to the given filename, so it can be replayed using &quot;source&quot;.</p>
<p>Note that all &quot;^(save|source)&quot;'s are commented out with a view to minimise recursion.</p>
<p>&quot;R&quot; - restart</p>
<p>Restart the debugger session.</p>
<p>&quot;rerun&quot; - rerun the current session</p>
<p>Return to any given position in the <b>true</b>-history list</p>
<p>&quot;|, ||&quot; - pipe output through the pager.</p>
<p>For &quot;|&quot;, we save &quot;OUT&quot; (the debugger's output filehandle) and &quot;STDOUT&quot; (the program's standard output). For &quot;||&quot;, we only save &quot;OUT&quot;. We open a pipe to the pager (restoring the output filehandles if this fails). If this is the &quot;|&quot; command, we also set up a &quot;SIGPIPE&quot; handler which will simply set $signal, sending us back into the debugger.</p>
<p>We then trim off the pipe symbols and &quot;redo&quot; the command loop at the &quot;PIPE&quot; label, causing us to evaluate the command in $cmd without reading another.</p>
<p><i>END OF COMMAND PARSING</i></p>
<p>Anything left in $cmd at this point is a Perl expression that we want to evaluate. We'll always evaluate in the user's context, and fully qualify any variables we might want to address in the &quot;DB&quot; package.</p>
<p><i>POST-COMMAND PROCESSING</i></p>
<p>After each command, we check to see if the command output was piped anywhere. If so, we go through the necessary code to unhook the pipe and go back to our standard filehandles for input and output.</p>
<p><i>COMMAND LOOP TERMINATION</i></p>
<p>When commands have finished executing, we come here. If the user closed the input filehandle, we turn on $fall_off_end to emulate a &quot;q&quot; command. We evaluate any post-prompt items. We restore $@, $!, $^E, $,, $/, &quot;$\&quot;, and $^W, and return a null list as expected by the Perl interpreter. The interpreter will then execute the next line and then return control to us again.</p> <h3>sub</h3>
<p>&quot;sub&quot; is called whenever a subroutine call happens in the program being debugged. The variable $DB::sub contains the name of the subroutine being called.</p>
<p>The core function of this subroutine is to actually call the sub in the proper context, capturing its output. This of course causes &quot;DB::DB&quot; to get called again, repeating until the subroutine ends and returns control to &quot;DB::sub&quot; again. Once control returns, &quot;DB::sub&quot; figures out whether or not to dump the return value, and returns its captured copy of the return value as its own return value. The value then feeds back into the program being debugged as if &quot;DB::sub&quot; hadn't been there at all.</p>
<p>&quot;sub&quot; does all the work of printing the subroutine entry and exit messages enabled by setting $frame. It notes what sub the autoloader got called for, and also prints the return value if needed (for the &quot;r&quot; command and if the 16 bit is set in $frame).</p>
<p>It also tracks the subroutine call depth by saving the current setting of $single in the @stack package global; if this exceeds the value in $deep, &quot;sub&quot; automatically turns on printing of the current depth by setting the 4 bit in $single. In any case, it keeps the current setting of stop/don't stop on entry to subs set as it currently is set.</p>
<p><i>caller()</i><i> support</i></p>
<p>If caller() is called from the package &quot;DB&quot;, it provides some additional data, in the following order:</p>
<ul> <li>$package <p>The package name the sub was in</p> </li> <li>$filename <p>The filename it was defined in</p> </li> <li>$line <p>The line number it was defined on</p> </li> <li>$subroutine <p>The subroutine name; &quot;(eval)&quot; if an &quot;eval&quot;().</p> </li> <li>$hasargs <p>1 if it has arguments, 0 if not</p> </li> <li>$wantarray <p>1 if array context, 0 if scalar context</p> </li> <li>$evaltext <p>The &quot;eval&quot;() text, if any (undefined for &quot;eval BLOCK&quot;)</p> </li> <li>$is_require <p>frame was created by a &quot;use&quot; or &quot;require&quot; statement</p> </li> <li>$hints <p>pragma information; subject to change between versions</p> </li> <li>$bitmask <p>pragma information; subject to change between versions</p> </li> <li>@DB::args <p>arguments with which the subroutine was invoked</p> </li>
</ul> <h2>EXTENDED COMMAND HANDLING AND THE COMMAND API</h2>
<p>In Perl 5.8.0, there was a major realignment of the commands and what they did, Most of the changes were to systematize the command structure and to eliminate commands that threw away user input without checking.</p>
<p>The following sections describe the code added to make it easy to support multiple command sets with conflicting command names. This section is a start at unifying all command processing to make it simpler to develop commands.</p>
<p>Note that all the cmd_[a-zA-Z] subroutines require the command name, a line number, and $dbline (the current line) as arguments.</p>
<p>Support functions in this section which have multiple modes of failure &quot;die&quot; on error; the rest simply return a false value.</p>
<p>The user-interface functions (all of the &quot;cmd_*&quot; functions) just output error messages.</p> <h3>%set</h3>
<p>The %set hash defines the mapping from command letter to subroutine name suffix.</p>
<p>%set is a two-level hash, indexed by set name and then by command name. Note that trying to set the CommandSet to &quot;foobar&quot; simply results in the 5.8.0 command set being used, since there's no top-level entry for &quot;foobar&quot;.</p> <h3>cmd_wrapper() (API)</h3>
<p>cmd_wrapper() allows the debugger to switch command sets depending on the value of the &quot;CommandSet&quot; option.</p>
<p>It tries to look up the command in the %set package-level <i>lexical</i> (which means external entities can't fiddle with it) and create the name of the sub to call based on the value found in the hash (if it's there). <i>All</i> of the commands to be handled in a set have to be added to %set; if they aren't found, the 5.8.0 equivalent is called (if there is one).</p>
<p>This code uses symbolic references.</p>
<p><i>&quot;cmd_a&quot;</i><i> (command)</i></p>
<p>The &quot;a&quot; command handles pre-execution actions. These are associated with a particular line, so they're stored in %dbline. We default to the current line if none is specified.</p>
<p><i>&quot;cmd_A&quot;</i><i> (command)</i></p>
<p>Delete actions. Similar to above, except the delete code is in a separate subroutine, &quot;delete_action&quot;.</p>
<p><i>&quot;delete_action&quot;</i><i> (API)</i></p>
<p>&quot;delete_action&quot; accepts either a line number or &quot;undef&quot;. If a line number is specified, we check for the line being executable (if it's not, it couldn't have had an action). If it is, we just take the action off (this will get any kind of an action, including breakpoints).</p>
<p><i>&quot;cmd_b&quot;</i><i> (command)</i></p>
<p>Set breakpoints. Since breakpoints can be set in so many places, in so many ways, conditionally or not, the breakpoint code is kind of complex. Mostly, we try to parse the command type, and then shuttle it off to an appropriate subroutine to actually do the work of setting the breakpoint in the right place.</p>
<p><i>&quot;break_on_load&quot;</i><i> (API)</i></p>
<p>We want to break when this file is loaded. Mark this file in the %break_on_load hash, and note that it has a breakpoint in %had_breakpoints.</p>
<p><i>&quot;report_break_on_load&quot;</i><i> (API)</i></p>
<p>Gives us an array of filenames that are set to break on load. Note that only files with break-on-load are in here, so simply showing the keys suffices.</p>
<p><i>&quot;cmd_b_load&quot;</i><i> (command)</i></p>
<p>We take the file passed in and try to find it in %INC (which maps modules to files they came from). We mark those files for break-on-load via &quot;break_on_load&quot; and then report that it was done.</p>
<p><i>$filename_error</i><i> (API package global)</i></p>
<p>Several of the functions we need to implement in the API need to work both on the current file and on other files. We don't want to duplicate code, so $filename_error is used to contain the name of the file that's being worked on (if it's not the current one).</p>
<p>We can now build functions in pairs: the basic function works on the current file, and uses $filename_error as part of its error message. Since this is initialized to &quot;&quot;, no filename will appear when we are working on the current file.</p>
<p>The second function is a wrapper which does the following:</p>
<ul> <li>Localizes $filename_error and sets it to the name of the file to be processed.</li> <li>Localizes the *dbline glob and reassigns it to point to the file we want to process.</li> <li>Calls the first function. <p>The first function works on the <i>current</i> file (i.e., the one we changed to), and prints $filename_error in the error message (the name of the other file) if it needs to. When the functions return, *dbline is restored to point to the actual current file (the one we're executing in) and $filename_error is restored to &quot;&quot;. This restores everything to the way it was before the second function was called at all.</p> <p>See the comments in &quot;breakable_line&quot; and &quot;breakable_line_in_file&quot; for more details.</p> </li>
</ul>
<p><i>breakable_line(from, to) (API)</i></p>
<p>The subroutine decides whether or not a line in the current file is breakable. It walks through @dbline within the range of lines specified, looking for the first line that is breakable.</p>
<p>If $to is greater than $from, the search moves forwards, finding the first line <i>after</i> $to that's breakable, if there is one.</p>
<p>If $from is greater than $to, the search goes <i>backwards</i>, finding the first line <i>before</i> $to that's breakable, if there is one.</p>
<p><i>breakable_line_in_filename(file, from, to) (API)</i></p>
<p>Like &quot;breakable_line&quot;, but look in another file.</p>
<p><i>break_on_line(lineno, [condition]) (API)</i></p>
<p>Adds a breakpoint with the specified condition (or 1 if no condition was specified) to the specified line. Dies if it can't.</p>
<p><i>cmd_b_line(line, [condition]) (command)</i></p>
<p>Wrapper for &quot;break_on_line&quot;. Prints the failure message if it doesn't work.</p>
<p><i>break_on_filename_line(file, line, [condition]) (API)</i></p>
<p>Switches to the file specified and then calls &quot;break_on_line&quot; to set the breakpoint.</p>
<p><i>break_on_filename_line_range(file, from, to, [condition]) (API)</i></p>
<p>Switch to another file, search the range of lines specified for an executable one, and put a breakpoint on the first one you find.</p>
<p><i>subroutine_filename_lines(subname, [condition]) (API)</i></p>
<p>Search for a subroutine within a given file. The condition is ignored. Uses &quot;find_sub&quot; to locate the desired subroutine.</p>
<p><i>break_subroutine(subname) (API)</i></p>
<p>Places a break on the first line possible in the specified subroutine. Uses &quot;subroutine_filename_lines&quot; to find the subroutine, and &quot;break_on_filename_line_range&quot; to place the break.</p>
<p><i>cmd_b_sub(subname, [condition]) (command)</i></p>
<p>We take the incoming subroutine name and fully-qualify it as best we can.</p>
<dl> 
<dt>1. If it's already fully-qualified, leave it alone.</dt> 
 
<dt>2. Try putting it in the current package.</dt> 
 
<dt>3. If it's not there, try putting it in CORE::GLOBAL if it exists there.</dt> 
 
<dt>4. If it starts with '::', put it in 'main::'.</dt> 

</dl>
<p>After all this cleanup, we call &quot;break_subroutine&quot; to try to set the breakpoint.</p>
<p><i>&quot;cmd_B&quot;</i><i> - delete breakpoint(s) (command)</i></p>
<p>The command mostly parses the command line and tries to turn the argument into a line spec. If it can't, it uses the current line. It then calls &quot;delete_breakpoint&quot; to actually do the work.</p>
<p>If &quot;*&quot; is specified, &quot;cmd_B&quot; calls &quot;delete_breakpoint&quot; with no arguments, thereby deleting all the breakpoints.</p>
<p><i>delete_breakpoint([line]) (API)</i></p>
<p>This actually does the work of deleting either a single breakpoint, or all of them.</p>
<p>For a single line, we look for it in @dbline. If it's nonbreakable, we just drop out with a message saying so. If it is, we remove the condition part of the 'condition\0action' that says there's a breakpoint here. If, after we've done that, there's nothing left, we delete the corresponding line in %dbline to signal that no action needs to be taken for this line.</p>
<p>For all breakpoints, we iterate through the keys of %had_breakpoints, which lists all currently-loaded files which have breakpoints. We then look at each line in each of these files, temporarily switching the %dbline and @dbline structures to point to the files in question, and do what we did in the single line case: delete the condition in @dbline, and delete the key in %dbline if nothing's left.</p>
<p>We then wholesale delete %postponed, %postponed_file, and %break_on_load, because these structures contain breakpoints for files and code that haven't been loaded yet. We can just kill these off because there are no magical debugger structures associated with them.</p>
<p><i>cmd_stop (command)</i></p>
<p>This is meant to be part of the new command API, but it isn't called or used anywhere else in the debugger. XXX It is probably meant for use in development of new commands.</p>
<p><i>&quot;cmd_e&quot;</i><i> - threads</i></p>
<p>Display the current thread id:</p>

<pre>        e
</pre>
<p>This could be how (when implemented) to send commands to this thread id (e cmd) or that thread id (e tid cmd).</p>
<p><i>&quot;cmd_E&quot;</i><i> - list of thread ids</i></p>
<p>Display the list of available thread ids:</p>

<pre>        E
</pre>
<p>This could be used (when implemented) to send commands to all threads (E cmd).</p>
<p><i>&quot;cmd_h&quot;</i><i> - help command (command)</i></p>
<p>Does the work of either</p>
<ul> <li>Showing all the debugger help</li> <li>Showing help for a specific command</li>
</ul>
<p><i>&quot;cmd_i&quot;</i><i> - inheritance display</i></p>
<p>Display the (nested) parentage of the module or object given.</p>
<p><i>&quot;cmd_l&quot;</i><i> - list lines (command)</i></p>
<p>Most of the command is taken up with transforming all the different line specification syntaxes into 'start-stop'. After that is done, the command runs a loop over @dbline for the specified range of lines. It handles the printing of each line and any markers (&quot;==&gt;&quot; for current line, &quot;b&quot; for break on this line, &quot;a&quot; for action on this line, &quot;:&quot; for this line breakable).</p>
<p>We save the last line listed in the $start global for further listing later.</p>
<p><i>&quot;cmd_L&quot;</i><i> - list breakpoints, actions, and watch expressions (command)</i></p>
<p>To list breakpoints, the command has to look determine where all of them are first. It starts a %had_breakpoints, which tells us what all files have breakpoints and/or actions. For each file, we switch the *dbline glob (the magic source and breakpoint data structures) to the file, and then look through %dbline for lines with breakpoints and/or actions, listing them out. We look through %postponed not-yet-compiled subroutines that have breakpoints, and through %postponed_file for not-yet-&quot;require&quot;'d files that have breakpoints.</p>
<p>Watchpoints are simpler: we just list the entries in @to_watch.</p>
<p><i>&quot;cmd_M&quot;</i><i> - list modules (command)</i></p>
<p>Just call &quot;list_modules&quot;.</p>
<p><i>&quot;cmd_o&quot;</i><i> - options (command)</i></p>
<p>If this is just &quot;o&quot; by itself, we list the current settings via &quot;dump_option&quot;. If there's a nonblank value following it, we pass that on to &quot;parse_options&quot; for processing.</p>
<p><i>&quot;cmd_O&quot;</i><i> - nonexistent in 5.8.x (command)</i></p>
<p>Advises the user that the O command has been renamed.</p>
<p><i>&quot;cmd_v&quot;</i><i> - view window (command)</i></p>
<p>Uses the $preview variable set in the second &quot;BEGIN&quot; block (q.v.) to move back a few lines to list the selected line in context. Uses &quot;cmd_l&quot; to do the actual listing after figuring out the range of line to request.</p>
<p><i>&quot;cmd_w&quot;</i><i> - add a watch expression (command)</i></p>
<p>The 5.8 version of this command adds a watch expression if one is specified; it does nothing if entered with no operands.</p>
<p>We extract the expression, save it, evaluate it in the user's context, and save the value. We'll re-evaluate it each time the debugger passes a line, and will stop (see the code at the top of the command loop) if the value of any of the expressions changes.</p>
<p><i>&quot;cmd_W&quot;</i><i> - delete watch expressions (command)</i></p>
<p>This command accepts either a watch expression to be removed from the list of watch expressions, or &quot;*&quot; to delete them all.</p>
<p>If &quot;*&quot; is specified, we simply empty the watch expression list and the watch expression value list. We also turn off the bit that says we've got watch expressions.</p>
<p>If an expression (or partial expression) is specified, we pattern-match through the expressions and remove the ones that match. We also discard the corresponding values. If no watch expressions are left, we turn off the <i>watching expressions</i> bit.</p> <h2>SUPPORT ROUTINES</h2>
<p>These are general support routines that are used in a number of places throughout the debugger.</p> <h3>save</h3>
<p><b>save()</b> saves the user's versions of globals that would mess us up in @saved, and installs the versions we like better.</p> <h3>&quot;print_lineinfo&quot; - show where we are now</h3>
<p>print_lineinfo prints whatever it is that it is handed; it prints it to the $LINEINFO filehandle instead of just printing it to STDOUT. This allows us to feed line information to a slave editor without messing up the debugger output.</p> <h3>&quot;postponed_sub&quot;</h3>
<p>Handles setting postponed breakpoints in subroutines once they're compiled. For breakpoints, we use &quot;DB::find_sub&quot; to locate the source file and line range for the subroutine, then mark the file as having a breakpoint, temporarily switch the *dbline glob over to the source file, and then search the given range of lines to find a breakable line. If we find one, we set the breakpoint on it, deleting the breakpoint from %postponed.</p> <h3>&quot;postponed&quot;</h3>
<p>Called after each required file is compiled, but before it is executed; also called if the name of a just-compiled subroutine is a key of %postponed. Propagates saved breakpoints (from &quot;b compile&quot;, &quot;b load&quot;, etc.) into the just-compiled code.</p>
<p>If this is a &quot;require&quot;'d file, the incoming parameter is the glob &quot;*{&quot;_&lt;$filename&quot;}&quot;, with $filename the name of the &quot;require&quot;'d file.</p>
<p>If it's a subroutine, the incoming parameter is the subroutine name.</p> <h3>&quot;dumpit&quot;</h3>
<p>&quot;dumpit&quot; is the debugger's wrapper around dumpvar.pl.</p>
<p>It gets a filehandle (to which &quot;dumpvar.pl&quot;'s output will be directed) and a reference to a variable (the thing to be dumped) as its input.</p>
<p>The incoming filehandle is selected for output (&quot;dumpvar.pl&quot; is printing to the currently-selected filehandle, thank you very much). The current values of the package globals $single and $trace are backed up in lexicals, and they are turned off (this keeps the debugger from trying to single-step through &quot;dumpvar.pl&quot; (I think.)). $frame is localized to preserve its current value and it is set to zero to prevent entry/exit messages from printing, and $doret is localized as well and set to -2 to prevent return values from being shown.</p>
<p>dumpit() then checks to see if it needs to load &quot;dumpvar.pl&quot; and tries to load it (note: if you have a &quot;dumpvar.pl&quot; ahead of the installed version in @INC, yours will be used instead. Possible security problem?).</p>
<p>It then checks to see if the subroutine &quot;main::dumpValue&quot; is now defined (it should have been defined by &quot;dumpvar.pl&quot;). If it has, dumpit() localizes the globals necessary for things to be sane when main::dumpValue() is called, and picks up the variable to be dumped from the parameter list.</p>
<p>It checks the package global %options to see if there's a &quot;dumpDepth&quot; specified. If not, -1 is assumed; if so, the supplied value gets passed on to &quot;dumpvar.pl&quot;. This tells &quot;dumpvar.pl&quot; where to leave off when dumping a structure: -1 means dump everything.</p>
<p>dumpValue() is then called if possible; if not, dumpit()just prints a warning.</p>
<p>In either case, $single, $trace, $frame, and $doret are restored and we then return to the caller.</p> <h3>&quot;print_trace&quot;</h3>
<p>&quot;print_trace&quot;'s job is to print a stack trace. It does this via the &quot;dump_trace&quot; routine, which actually does all the ferreting-out of the stack trace data. &quot;print_trace&quot; takes care of formatting it nicely and printing it to the proper filehandle.</p>
<p>Parameters:</p>
<ul> <li>The filehandle to print to.</li> <li>How many frames to skip before starting trace.</li> <li>How many frames to print.</li> <li>A flag: if true, print a <i>short</i> trace without filenames, line numbers, or arguments</li>
</ul>
<p>The original comment below seems to be noting that the traceback may not be correct if this routine is called in a tied method.</p> <h3>dump_trace(skip[,count])</h3>
<p>Actually collect the traceback information available via caller(). It does some filtering and cleanup of the data, but mostly it just collects it to make print_trace()'s job easier.</p>
<p>&quot;skip&quot; defines the number of stack frames to be skipped, working backwards from the most current. &quot;count&quot; determines the total number of frames to be returned; all of them (well, the first 10^9) are returned if &quot;count&quot; is omitted.</p>
<p>This routine returns a list of hashes, from most-recent to least-recent stack frame. Each has the following keys and values:</p>
<ul> <li>&quot;context&quot; - &quot;.&quot; (null), &quot;$&quot; (scalar), or &quot;@&quot; (array)</li> <li>&quot;sub&quot; - subroutine name, or &quot;eval&quot; information</li> <li>&quot;args&quot; - undef, or a reference to an array of arguments</li> <li>&quot;file&quot; - the file in which this item was defined (if any)</li> <li>&quot;line&quot; - the line on which it was defined</li>
</ul> <h3>action()</h3>
<p>action() takes input provided as the argument to an add-action command, either pre- or post-, and makes sure it's a complete command. It doesn't do any fancy parsing; it just keeps reading input until it gets a string without a trailing backslash.</p> <h3>unbalanced</h3>
<p>This routine mostly just packages up a regular expression to be used to check that the thing it's being matched against has properly-matched curly braces.</p>
<p>Of note is the definition of the $balanced_brace_re global via &quot;||=&quot;, which speeds things up by only creating the qr//'ed expression once; if it's already defined, we don't try to define it again. A speed hack.</p> <h3>gets()</h3>
<p>gets() is a primitive (very primitive) routine to read continuations. It was devised for reading continuations for actions. it just reads more input with readline() and returns it.</p> <h3>DB::system() - handle calls to&lt;<b>system()</b>&gt; without messing up the debugger</h3>
<p>The system() function assumes that it can just go ahead and use STDIN and STDOUT, but under the debugger, we want it to use the debugger's input and outout filehandles.</p>
<p>DB::system() socks away the program's STDIN and STDOUT, and then substitutes the debugger's IN and OUT filehandles for them. It does the system() call, and then puts everything back again.</p> <h2>TTY MANAGEMENT</h2>
<p>The subs here do some of the terminal management for multiple debuggers.</p> <h3>setterm</h3>
<p>Top-level function called when we want to set up a new terminal for use by the debugger.</p>
<p>If the &quot;noTTY&quot; debugger option was set, we'll either use the terminal supplied (the value of the &quot;noTTY&quot; option), or we'll use &quot;Term::Rendezvous&quot; to find one. If we're a forked debugger, we call &quot;resetterm&quot; to try to get a whole new terminal if we can.</p>
<p>In either case, we set up the terminal next. If the &quot;ReadLine&quot; option was true, we'll get a &quot;Term::ReadLine&quot; object for the current terminal and save the appropriate attributes. We then</p> <h2>GET_FORK_TTY EXAMPLE FUNCTIONS</h2>
<p>When the process being debugged forks, or the process invokes a command via system() which starts a new debugger, we need to be able to get a new &quot;IN&quot; and &quot;OUT&quot; filehandle for the new debugger. Otherwise, the two processes fight over the terminal, and you can never quite be sure who's going to get the input you're typing.</p>
<p>&quot;get_fork_TTY&quot; is a glob-aliased function which calls the real function that is tasked with doing all the necessary operating system mojo to get a new TTY (and probably another window) and to direct the new debugger to read and write there.</p>
<p>The debugger provides &quot;get_fork_TTY&quot; functions which work for X Windows, OS/2, and Mac OS X. Other systems are not supported. You are encouraged to write &quot;get_fork_TTY&quot; functions which work for <i>your</i> platform and contribute them.</p>
<p><i>&quot;xterm_get_fork_TTY&quot;</i><i></i></p>
<p>This function provides the &quot;get_fork_TTY&quot; function for X windows. If a program running under the debugger forks, a new &lt;xterm&gt; window is opened and the subsidiary debugger is directed there.</p>
<p>The open() call is of particular note here. We have the new &quot;xterm&quot; we're spawning route file number 3 to STDOUT, and then execute the &quot;tty&quot; command (which prints the device name of the TTY we'll want to use for input and output to STDOUT, then &quot;sleep&quot; for a very long time, routing this output to file number 3. This way we can simply read from the &lt;XT&gt; filehandle (which is STDOUT from the <i>commands</i> we ran) to get the TTY we want to use.</p>
<p>Only works if &quot;xterm&quot; is in your path and $ENV{DISPLAY}, etc. are properly set up.</p>
<p><i>&quot;os2_get_fork_TTY&quot;</i><i></i></p>
<p>XXX It behooves an OS/2 expert to write the necessary documentation for this!</p>
<p><i>&quot;macosx_get_fork_TTY&quot;</i><i></i></p>
<p>The Mac OS X version uses AppleScript to tell Terminal.app to create a new window.</p> <h3>create_IN_OUT($flags)</h3>
<p>Create a new pair of filehandles, pointing to a new TTY. If impossible, try to diagnose why.</p>
<p>Flags are:</p>
<ul> <li>1 - Don't know how to create a new TTY.</li> <li>2 - Debugger has forked, but we can't get a new TTY.</li> <li>4 - standard debugger startup is happening.</li>
</ul> <h3>&quot;resetterm&quot;</h3>
<p>Handles rejiggering the prompt when we've forked off a new debugger.</p>
<p>If the new debugger happened because of a system() that invoked a program under the debugger, the arrow between the old pid and the new in the prompt has <i>two</i> dashes instead of one.</p>
<p>We take the current list of pids and add this one to the end. If there isn't any list yet, we make one up out of the initial pid associated with the terminal and our new pid, sticking an arrow (either one-dashed or two dashed) in between them.</p>
<p>If &quot;CreateTTY&quot; is off, or &quot;resetterm&quot; was called with no arguments, we don't try to create a new IN and OUT filehandle. Otherwise, we go ahead and try to do that.</p> <h3>&quot;readline&quot;</h3>
<p>First, we handle stuff in the typeahead buffer. If there is any, we shift off the next line, print a message saying we got it, add it to the terminal history (if possible), and return it.</p>
<p>If there's nothing in the typeahead buffer, check the command filehandle stack. If there are any filehandles there, read from the last one, and return the line if we got one. If not, we pop the filehandle off and close it, and try the next one up the stack.</p>
<p>If we've emptied the filehandle stack, we check to see if we've got a socket open, and we read that and return it if we do. If we don't, we just call the core readline() and return its value.</p> <h2>OPTIONS SUPPORT ROUTINES</h2>
<p>These routines handle listing and setting option values.</p> <h3>&quot;dump_option&quot; - list the current value of an option setting</h3>
<p>This routine uses &quot;option_val&quot; to look up the value for an option. It cleans up escaped single-quotes and then displays the option and its value.</p> <h3>&quot;option_val&quot; - find the current value of an option</h3>
<p>This can't just be a simple hash lookup because of the indirect way that the option values are stored. Some are retrieved by calling a subroutine, some are just variables.</p>
<p>You must supply a default value to be used in case the option isn't set.</p> <h3>&quot;parse_options&quot;</h3>
<p>Handles the parsing and execution of option setting/displaying commands.</p>
<p>An option entered by itself is assumed to be <i>set me to 1</i> (the default value) if the option is a boolean one. If not, the user is prompted to enter a valid value or to query the current value (via &quot;option? &quot;).</p>
<p>If &quot;option=value&quot; is entered, we try to extract a quoted string from the value (if it is quoted). If it's not, we just use the whole value as-is.</p>
<p>We load any modules required to service this option, and then we set it: if it just gets stuck in a variable, we do that; if there's a subroutine to handle setting the option, we call that.</p>
<p>Finally, if we're running in interactive mode, we display the effect of the user's command back to the terminal, skipping this if we're setting things during initialization.</p> <h2>RESTART SUPPORT</h2>
<p>These routines are used to store (and restore) lists of items in environment variables during a restart.</p> <h3>set_list</h3>
<p>Set_list packages up items to be stored in a set of environment variables (VAR_n, containing the number of items, and VAR_0, VAR_1, etc., containing the values). Values outside the standard ASCII charset are stored by encoding then as hexadecimal values.</p> <h3>get_list</h3>
<p>Reverse the set_list operation: grab VAR_n to see how many we should be getting back, and then pull VAR_0, VAR_1. etc. back out.</p> <h2>MISCELLANEOUS SIGNAL AND I/O MANAGEMENT</h2> <h3><b>catch()</b></h3>
<p>The catch() subroutine is the essence of fast and low-impact. We simply set an already-existing global scalar variable to a constant value. This avoids allocating any memory possibly in the middle of something that will get all confused if we do, particularly under <i>unsafe signals</i>.</p> <h3>warn()</h3>
<p>&quot;warn&quot; emits a warning, by joining together its arguments and printing them, with couple of fillips.</p>
<p>If the composited message <i>doesn't</i> end with a newline, we automatically add $! and a newline to the end of the message. The subroutine expects $OUT to be set to the filehandle to be used to output warnings; it makes no assumptions about what filehandles are available.</p> <h2>INITIALIZATION TTY SUPPORT</h2> <h3>&quot;reset_IN_OUT&quot;</h3>
<p>This routine handles restoring the debugger's input and output filehandles after we've tried and failed to move them elsewhere. In addition, it assigns the debugger's output filehandle to $LINEINFO if it was already open there.</p> <h2>OPTION SUPPORT ROUTINES</h2>
<p>The following routines are used to process some of the more complicated debugger options.</p> <h3>&quot;TTY&quot;</h3>
<p>Sets the input and output filehandles to the specified files or pipes. If the terminal supports switching, we go ahead and do it. If not, and there's already a terminal in place, we save the information to take effect on restart.</p>
<p>If there's no terminal yet (for instance, during debugger initialization), we go ahead and set $console and $tty to the file indicated.</p> <h3>&quot;noTTY&quot;</h3>
<p>Sets the $notty global, controlling whether or not the debugger tries to get a terminal to read from. If called after a terminal is already in place, we save the value to use it if we're restarted.</p> <h3>&quot;ReadLine&quot;</h3>
<p>Sets the $rl option variable. If 0, we use &quot;Term::ReadLine::Stub&quot; (essentially, no &quot;readline&quot; processing on this <i>terminal</i>). Otherwise, we use &quot;Term::ReadLine&quot;. Can't be changed after a terminal's in place; we save the value in case a restart is done so we can change it then.</p> <h3>&quot;RemotePort&quot;</h3>
<p>Sets the port that the debugger will try to connect to when starting up. If the terminal's already been set up, we can't do it, but we remember the setting in case the user does a restart.</p> <h3>&quot;tkRunning&quot;</h3>
<p>Checks with the terminal to see if &quot;Tk&quot; is running, and returns true or false. Returns false if the current terminal doesn't support &quot;readline&quot;.</p> <h3>&quot;NonStop&quot;</h3>
<p>Sets nonstop mode. If a terminal's already been set up, it's too late; the debugger remembers the setting in case you restart, though.</p> <h3>&quot;pager&quot;</h3>
<p>Set up the $pager variable. Adds a pipe to the front unless there's one there already.</p> <h3>&quot;shellBang&quot;</h3>
<p>Sets the shell escape command, and generates a printable copy to be used in the help.</p> <h3>&quot;ornaments&quot;</h3>
<p>If the terminal has its own ornaments, fetch them. Otherwise accept whatever was passed as the argument. (This means you can't override the terminal's ornaments.)</p> <h3>&quot;recallCommand&quot;</h3>
<p>Sets the recall command, and builds a printable version which will appear in the help text.</p> <h3>&quot;LineInfo&quot; - where the line number information goes</h3>
<p>Called with no arguments, returns the file or pipe that line info should go to.</p>
<p>Called with an argument (a file or a pipe), it opens that onto the &quot;LINEINFO&quot; filehandle, unbuffers the filehandle, and then returns the file or pipe again to the caller.</p> <h2>COMMAND SUPPORT ROUTINES</h2>
<p>These subroutines provide functionality for various commands.</p> <h3>&quot;list_modules&quot;</h3>
<p>For the &quot;M&quot; command: list modules loaded and their versions. Essentially just runs through the keys in %INC, picks each package's $VERSION variable, gets the file name, and formats the information for output.</p> <h3>sethelp()</h3>
<p>Sets up the monster string used to format and print the help.</p>
<p><i>HELP MESSAGE FORMAT</i></p>
<p>The help message is a peculiar format unto itself; it mixes &quot;pod&quot; <i>ornaments</i> (&quot;&quot; &quot;<i></i>&quot;) with tabs to come up with a format that's fairly easy to parse and portable, but which still allows the help to be a little nicer than just plain text.</p>
<p>Essentially, you define the command name (usually marked up with &quot;&quot; and &quot;<i></i>&quot;), followed by a tab, and then the descriptive text, ending in a newline. The descriptive text can also be marked up in the same way. If you need to continue the descriptive text to another line, start that line with just tabs and then enter the marked-up text.</p>
<p>If you are modifying the help text, <i>be careful</i>. The help-string parser is not very sophisticated, and if you don't follow these rules it will mangle the help beyond hope until you fix the string.</p> <h3>print_help()</h3>
<p>Most of what &quot;print_help&quot; does is just text formatting. It finds the &quot;B&quot; and &quot;I&quot; ornaments, cleans them off, and substitutes the proper terminal control characters to simulate them (courtesy of &quot;Term::ReadLine::TermCap&quot;).</p> <h3>&quot;fix_less&quot;</h3>
<p>This routine does a lot of gyrations to be sure that the pager is &quot;less&quot;. It checks for &quot;less&quot; masquerading as &quot;more&quot; and records the result in $ENV{LESS} so we don't have to go through doing the stats again.</p> <h2>DIE AND WARN MANAGEMENT</h2> <h3>&quot;diesignal&quot;</h3>
<p>&quot;diesignal&quot; is a just-drop-dead &quot;die&quot; handler. It's most useful when trying to debug a debugger problem.</p>
<p>It does its best to report the error that occurred, and then forces the program, debugger, and everything to die.</p> <h3>&quot;dbwarn&quot;</h3>
<p>The debugger's own default $SIG{__WARN__} handler. We load &quot;Carp&quot; to be able to get a stack trace, and output the warning message vi DB::dbwarn().</p> <h3>&quot;dbdie&quot;</h3>
<p>The debugger's own $SIG{__DIE__} handler. Handles providing a stack trace by loading &quot;Carp&quot; and calling Carp::longmess() to get it. We turn off single stepping and tracing during the call to &quot;Carp::longmess&quot; to avoid debugging it - we just want to use it.</p>
<p>If &quot;dieLevel&quot; is zero, we let the program being debugged handle the exceptions. If it's 1, you get backtraces for any exception. If it's 2, the debugger takes over all exception handling, printing a backtrace and displaying the exception via its dbwarn() routine.</p> <h3>warnlevel()</h3>
<p>Set the $DB::warnLevel variable that stores the value of the &quot;warnLevel&quot; option. Calling warnLevel() with a positive value results in the debugger taking over all warning handlers. Setting &quot;warnLevel&quot; to zero leaves any warning handlers set up by the program being debugged in place.</p> <h3>&quot;dielevel&quot;</h3>
<p>Similar to &quot;warnLevel&quot;. Non-zero values for &quot;dieLevel&quot; result in the DB::dbdie() function overriding any other die() handler. Setting it to zero lets you use your own die() handler.</p> <h3>&quot;signalLevel&quot;</h3>
<p>Number three in a series: set &quot;signalLevel&quot; to zero to keep your own signal handler for &quot;SIGSEGV&quot; and/or &quot;SIGBUS&quot;. Otherwise, the debugger takes over and handles them with DB::diesignal().</p> <h2>SUBROUTINE DECODING SUPPORT</h2>
<p>These subroutines are used during the &quot;x&quot; and &quot;X&quot; commands to try to produce as much information as possible about a code reference. They use Devel::Peek to try to find the glob in which this code reference lives (if it does) - this allows us to actually code references which correspond to named subroutines (including those aliased via glob assignment).</p> <h3>CvGV_name()</h3>
<p>Wrapper for &quot;CvGV_name_or_bust&quot;; tries to get the name of a reference via that routine. If this fails, return the reference again (when the reference is stringified, it'll come out as SOMETHING(0x...)).</p> <h3>&quot;CvGV_name_or_bust&quot; <i>coderef</i></h3>
<p>Calls Devel::Peek to try to find the glob the ref lives in; returns &quot;undef&quot; if Devel::Peek can't be loaded, or if &quot;Devel::Peek::CvGV&quot; can't find a glob for this ref.</p>
<p>Returns &quot;<i>package</i>::<i>glob name</i>&quot; if the code ref is found in a glob.</p> <h3>&quot;find_sub&quot;</h3>
<p>A utility routine used in various places; finds the file where a subroutine was defined, and returns that filename and a line-number range.</p>
<p>Tries to use @sub first; if it can't find it there, it tries building a reference to the subroutine and uses &quot;CvGV_name_or_bust&quot; to locate it, loading it into @sub as a side effect (XXX I think). If it can't find it this way, it brute-force searches %sub, checking for identical references.</p> <h3>&quot;methods&quot;</h3>
<p>A subroutine that uses the utility function &quot;methods_via&quot; to find all the methods in the class corresponding to the current reference and in &quot;UNIVERSAL&quot;.</p> <h3>&quot;methods_via($class, $prefix, $crawl_upward)&quot;</h3>
<p>&quot;methods_via&quot; does the work of crawling up the @ISA tree and reporting all the parent class methods. $class is the name of the next class to try; $prefix is the message prefix, which gets built up as we go up the @ISA tree to show parentage; $crawl_upward is 1 if we should try to go higher in the @ISA tree, 0 if we should stop.</p> <h3>&quot;setman&quot; - figure out which command to use to show documentation</h3>
<p>Just checks the contents of $^O and sets the $doccmd global accordingly.</p> <h3>&quot;runman&quot; - run the appropriate command to show documentation</h3>
<p>Accepts a man page name; runs the appropriate command to display it (set up during debugger initialization). Uses &quot;DB::system&quot; to avoid mucking up the program's STDIN and STDOUT.</p> <h2>DEBUGGER INITIALIZATION - THE SECOND BEGIN BLOCK</h2>
<p>Because of the way the debugger interface to the Perl core is designed, any debugger package globals that DB::sub() requires have to be defined before any subroutines can be called. These are defined in the second &quot;BEGIN&quot; block.</p>
<p>This block sets things up so that (basically) the world is sane before the debugger starts executing. We set up various variables that the debugger has to have set up before the Perl core starts running:</p>
<ul> <li>The debugger's own filehandles (copies of STD and STDOUT for now).</li> <li>Characters for shell escapes, the recall command, and the history command.</li> <li>The maximum recursion depth.</li> <li>The size of a &quot;w&quot; command's window.</li> <li>The before-this-line context to be printed in a &quot;v&quot; (view a window around this line) command.</li> <li>The fact that we're not in a sub at all right now.</li> <li>The default SIGINT handler for the debugger.</li> <li>The appropriate value of the flag in $^D that says the debugger is running</li> <li>The current debugger recursion level</li> <li>The list of postponed items and the $single stack (XXX define this)</li> <li>That we want no return values and no subroutine entry/exit trace.</li>
</ul> <h2>READLINE SUPPORT - COMPLETION FUNCTION</h2> <h3>db_complete</h3>
<p>&quot;readline&quot; support - adds command completion to basic &quot;readline&quot;.</p>
<p>Returns a list of possible completions to &quot;readline&quot; when invoked. &quot;readline&quot; will print the longest common substring following the text already entered.</p>
<p>If there is only a single possible completion, &quot;readline&quot; will use it in full.</p>
<p>This code uses &quot;map&quot; and &quot;grep&quot; heavily to create lists of possible completion. Think LISP in this section.</p>
<p><i>&quot;b postpone|compile&quot;</i><i></i></p>
<ul> <li>Find all the subroutines that might match in this package</li> <li>Add &quot;postpone&quot;, &quot;load&quot;, and &quot;compile&quot; as possibles (we may be completing the keyword itself)</li> <li>Include all the rest of the subs that are known</li> <li>&quot;grep&quot; out the ones that match the text we have so far</li> <li>Return this as the list of possible completions</li>
</ul>
<p><i>&quot;b load&quot;</i><i></i></p>
<p>Get all the possible files from @INC as it currently stands and select the ones that match the text so far.</p>
<p><i>&quot;V&quot;</i><i> (list variable) and </i><i>&quot;m&quot;</i><i> (list modules)</i></p>
<p>There are two entry points for these commands:</p>
<p>Unqualified package names</p>
<p>Get the top-level packages and grab everything that matches the text so far. For each match, recursively complete the partial packages to get all possible matching packages. Return this sorted list.</p>
<p>Qualified package names</p>
<p>Take a partially-qualified package and find all subpackages for it by getting all the subpackages for the package so far, matching all the subpackages against the text, and discarding all of them which start with 'main::'. Return this list.</p>
<p><i>&quot;f&quot;</i><i> - switch files</i></p>
<p>Here, we want to get a fully-qualified filename for the &quot;f&quot; command. Possibilities are:</p>
<dl> 
<dt>1. The original source file itself</dt> 
 
<dt>2. A file from @INC</dt> 
 
<dt>3. An &quot;eval&quot; (the debugger gets a &quot;(eval N)&quot; fake file for each &quot;eval&quot;).</dt> 

</dl>
<p>Under the debugger, source files are represented as &quot;_&lt;/fullpath/to/file&quot; (&quot;eval&quot;s are &quot;_&lt;(eval NNN)&quot;) keys in %main::. We pull all of these out of %main::, add the initial source file, and extract the ones that match the completion text so far.</p>
<p><i>Subroutine name completion</i></p>
<p>We look through all of the defined subs (the keys of %sub) and return both all the possible matches to the subroutine name plus all the matches qualified to the current package.</p>
<p><i>Scalar, array, and hash completion: partially qualified package</i></p>
<p>Much like the above, except we have to do a little more cleanup:</p>
<ul> <li>Determine the package that the symbol is in. Put it in &quot;::&quot; (effectively &quot;main::&quot;) if no package is specified.</li> <li>Figure out the prefix vs. what needs completing.</li> <li>Look through all the symbols in the package. &quot;grep&quot; out all the possible hashes/arrays/scalars, and then &quot;grep&quot; the possible matches out of those. &quot;map&quot; the prefix onto all the possibilities.</li> <li>If there's only one hit, and it's a package qualifier, and it's not equal to the initial text, re-complete it using the symbol we actually found.</li>
</ul>
<p><i>Symbol completion: current package or package </i><i>&quot;main&quot;</i><i>.</i></p>
<ul> <li>If it's &quot;main&quot;, delete main to just get &quot;::&quot; leading.</li> <li>We set the prefix to the item's sigil, and trim off the sigil to get the text to be completed.</li> <li>If the package is &quot;::&quot; (&quot;main&quot;), create an empty list; if it's something else, create a list of all the packages known. Append whichever list to a list of all the possible symbols in the current package. &quot;grep&quot; out the matches to the text entered so far, then &quot;map&quot; the prefix back onto the symbols.</li> <li>If there's only one hit, it's a package qualifier, and it's not equal to the initial text, recomplete using this symbol.</li>
</ul>
<p><i>Options</i></p>
<p>We use option_val() to look up the current value of the option. If there's only a single value, we complete the command in such a way that it is a complete command for setting the option in question. If there are multiple possible values, we generate a command consisting of the option plus a trailing question mark, which, if executed, will list the current value of the option.</p>
<p><i>Filename completion</i></p>
<p>For entering filenames. We simply call &quot;readline&quot;'s filename_list() method with the completion text to get the possible completions.</p> <h2>MISCELLANEOUS SUPPORT FUNCTIONS</h2>
<p>Functions that possibly ought to be somewhere else.</p> <h3>end_report</h3>
<p>Say we're done.</p> <h3>clean_ENV</h3>
<p>If we have $ini_pids, save it in the environment; else remove it from the environment. Used by the &quot;R&quot; (restart) command.</p>
<dl> 
<dt>rerun</dt> 
<dd>Rerun the current session to:  <pre>    rerun        current position
    rerun 4      command number 4
    rerun -4     current command minus 4 (go back 4 steps)
    </pre> <p>Whether this always makes sense, in the current context is unknowable, and is in part left as a useful exersize for the reader. This sub returns the appropriate arguments to rerun the current session.</p> </dd> 
<dt>restart</dt> 
<dd>Restarting the debugger is a complex operation that occurs in several phases. First, we try to reconstruct the command line that was used to invoke Perl and the debugger. <p>After the command line has been reconstructed, the next step is to save the debugger's status in environment variables. The &quot;DB::set_list&quot; routine is used to save aggregate variables (both hashes and arrays); scalars are just popped into environment variables directly.</p> <p>The most complex part of this is the saving of all of the breakpoints. They can live in an awful lot of places, and we have to go through all of them, find the breakpoints, and then save them in the appropriate environment variable via &quot;DB::set_list&quot;.</p> <p>After all the debugger status has been saved, we take the command we built up and then return it, so we can exec() it. The debugger will spot the &quot;PERLDB_RESTART&quot; environment variable and realize it needs to reload its state from the environment.</p> </dd>
</dl> <h2>END PROCESSING - THE &quot;END&quot; BLOCK</h2>
<p>Come here at the very end of processing. We want to go into a loop where we allow the user to enter commands and interact with the debugger, but we don't want anything else to execute.</p>
<p>First we set the $finished variable, so that some commands that shouldn't be run after the end of program quit working.</p>
<p>We then figure out whether we're truly done (as in the user entered a &quot;q&quot; command, or we finished execution while running nonstop). If we aren't, we set $single to 1 (causing the debugger to get control again).</p>
<p>We then call DB::fake::at_exit(), which returns the &quot;Use 'q' to quit ...&quot; message and returns control to the debugger. Repeat.</p>
<p>When the user finally enters a &quot;q&quot; command, $fall_off_end is set to 1 and the &quot;END&quot; block simply exits with $single set to 0 (don't break, run to completion.).</p> <h2>PRE-5.8 COMMANDS</h2>
<p>Some of the commands changed function quite a bit in the 5.8 command realignment, so much so that the old code had to be replaced completely. Because we wanted to retain the option of being able to go back to the former command set, we moved the old code off to this section.</p>
<p>There's an awful lot of duplicated code here. We've duplicated the comments to keep things clear.</p> <h3>Null command</h3>
<p>Does nothing. Used to <i>turn off</i> commands.</p> <h3>Old &quot;a&quot; command.</h3>
<p>This version added actions if you supplied them, and deleted them if you didn't.</p> <h3>Old &quot;b&quot; command</h3>
<p>Add breakpoints.</p> <h3>Old &quot;D&quot; command.</h3>
<p>Delete all breakpoints unconditionally.</p> <h3>Old &quot;h&quot; command</h3>
<p>Print help. Defaults to printing the long-form help; the 5.8 version prints the summary by default.</p> <h3>Old &quot;W&quot; command</h3>
<p>&quot;W &lt;expr&gt;&quot; adds a watch expression, &quot;W&quot; deletes them all.</p> <h2>PRE-AND-POST-PROMPT COMMANDS AND ACTIONS</h2>
<p>The debugger used to have a bunch of nearly-identical code to handle the pre-and-post-prompt action commands. &quot;cmd_pre590_prepost&quot; and &quot;cmd_prepost&quot; unify all this into one set of code to handle the appropriate actions.</p> <h3>&quot;cmd_pre590_prepost&quot;</h3>
<p>A small wrapper around &quot;cmd_prepost&quot;; it makes sure that the default doesn't do something destructive. In pre 5.8 debuggers, the default action was to delete all the actions.</p> <h3>&quot;cmd_prepost&quot;</h3>
<p>Actually does all the handling for &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;{{&quot;, &quot;{&quot;, etc. Since the lists of actions are all held in arrays that are pointed to by references anyway, all we have to do is pick the right array reference and then use generic code to all, delete, or list actions.</p> <h2>&quot;DB::fake&quot;</h2>
<p>Contains the &quot;at_exit&quot; routine that the debugger uses to issue the &quot;Debugged program terminated ...&quot; message after the program completes. See the &quot;END&quot; block documentation for more details.</p>
