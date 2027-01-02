---
title: "Carp::Datum(3)"
name: "carp-datum"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carp-datum/"
description: "Carp::Datum – Debugging And Tracing Ultimate Module"
---

<p>Carp::Datum – Debugging And Tracing Ultimate Module</p> <h2>SYNOPSIS</h2>
<pre><code> # In modules
 use Carp::Datum;
 
 # Programming by contract
 sub routine {
     DFEATURE my $f_, "optional message";    # $f_ is a lexical lvalue here
     my ($a, $b) = @_;
     DREQUIRE $a &gt; $b, "a &gt; b";
     $a += 1; $b += 1;
     DASSERT $a &gt; $b, "ordering a &gt; b preserved";
     my $result = $b - $a;
     DENSURE $result &lt; 0;
     return DVAL $result;
 }
 
 # Tracing
 DTRACE "this is a debug message";
 DTRACE TRC_NOTICE, "note: a = ", $a, " is positive";
 DTRACE {-level =&gt; TRC_NOTICE, -marker =&gt; "!!"}, "note with marker";
 
 # Returning
 return DVAL $scalar;     # single value
 return DARY @list;       # list of values
 # In application's main
 use Carp::Datum qw(:all on);      # turns Datum "on" or "off"
 DLOAD_CONFIG(-file =&gt; "debug.cf", -config =&gt; "config string");</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Carp::Datum&quot; module brings powerful debugging and tracing features to development code: automatic flow tracing, returned value tracing, assertions, and debugging traces. Its various functions may be customized dynamically (i.e. at run time) via a configuration language allowing selective activation on a routine, file, or object type basis. See Carp::Datum::Cfg for configuration defails.</p>
<p>&quot;Carp::Datum&quot; traces are implemented on top of &quot;Log::Agent&quot; and go to its debugging channel. This lets the application have full control of the final destination of the debugging information (logfile, syslog, etc...).</p>
<p>&quot;Carp::Datum&quot; can be globally turned on or off by the application. It is off by default, which means no control flow tracing (routine entry and exit), and no returned value tracing. However, assertions are still fully monitored, and the &quot;DTRACE&quot; calls are redirected to &quot;Log::Agent&quot;.</p>
<p>The C version of &quot;Carp::Datum&quot; is implemented with macros, which may be redefined to nothing to remove all assertions in the released code. The Perl version cannot be handled that way, but comes with a &quot;Carp::Datum::Strip&quot; module that will <b>lexically</b> remove all the assertions, leaving only &quot;DTRACE&quot; calls. Modules using &quot;Carp::Datum&quot; can make use of &quot;Carp::Datum::MakeMaker&quot; in their Makefile.PL to request stripping at build time. See Carp::Datum::MakeMaker for instructions.</p>
<p>Here is a small example showing what traces look like, and what happens by default on assertion failure. Since &quot;Log::Agent&quot; is not being customized, the debugging channel is STDERR. In real life, one would probably customize Log::Agent with a file driver, and redirect the debug channel to a file separate from both STDOUT and STDERR.</p>
<p>First, the script, with line number:</p>

<pre>  1 #!/usr/bin/perl
  2
  3 use Carp::Datum qw(:all on);
  4
  5 DFEATURE my $f_;
  6
  7 show_inv(2, 0.5, 0);
  8
  9 sub show_inv {
 10      DFEATURE my $f_;
 11      foreach (@_) {
 12          print &quot;Inverse of $_ is &quot;, inv($_), &quot;\n&quot;;
 13      }
 14      return DVOID;
 15 }
 16
 17  sub inv {
 18      DFEATURE my $f_;
 19      my ($x) = @_;
 20      DREQUIRE $x != 0, &quot;x=$x not null&quot;;
 21      return DVAL 1 / $x;
 22  }
 23
</pre>
<p>What goes to STDOUT:</p>

<pre> Inverse of 2 is 0.5
 Inverse of 0.5 is 2
 FATAL: PANIC: pre-condition FAILED: x=0 not null ($x != 0) [./demo:20]
</pre>
<p>The debugging output on STDERR:</p>

<pre>    +-&gt; global [./demo:5]
    |  +-&gt; main::show_inv(2, 0.5, 0) from global at ./demo:7 [./demo:10]
    |  |  +-&gt; main::inv(2) from main::show_inv() at ./demo:12 [./demo:18]
    |  |  |  Returning: (0.5) [./demo:21]
    |  |  +-&lt; main::inv(2) from main::show_inv() at ./demo:12
    |  |  +-&gt; main::inv(0.5) from main::show_inv() at ./demo:12 [./demo:18]
    |  |  |  Returning: (2) [./demo:21]
    |  |  +-&lt; main::inv(0.5) from main::show_inv() at ./demo:12
    |  |  +-&gt; main::inv(0) from main::show_inv() at ./demo:12 [./demo:18]
 !! |  |  |  pre-condition FAILED: x=0 not null ($x != 0) [./demo:20]
 !! |  |  |  main::inv(0) called at ./demo line 12
 !! |  |  |  main::show_inv(2, 0.5, 0) called at ./demo line 7
 ** |  |  |  FATAL: PANIC: pre-condition FAILED: x=0 not null ($x != 0) [./demo:20]
    |  |  +-&lt; main::inv(0) from main::show_inv() at ./demo:12
    |  +-&lt; main::show_inv(2, 0.5, 0) from global at ./demo:7
    +-&lt; global
</pre>
<p>The last three lines were manually re-ordered for this manpage: because of the pre-condition failure, Perl enters its global object destruction routine, and the destruction order of the lexicals is not right. The $f_ in <b>show_inv()</b> is destroyed before the one in <b>inv()</b>, resulting in the inversion. To better please the eye, it has been fixed. And the PANIC is emitted when the pre-condition failure is detected, but it would have messed up the trace example.</p>
<p>Note that the stack dump is prefixed with the &quot;!!&quot; token, and the fatal error is tagged with &quot;**&quot;. This is a visual aid only, to quickly locate troubles in logfiles by catching the eye.</p>
<p>Routine entry and exit are tagged, returned values and parameters are shown, and the immediate caller of each routine is also traced. The final tags &quot;from global at ./demo:7 [./demo:10]&quot; refer to the file name (here the script used was called &quot;demo&quot;) and the line number where the call to the &quot;Carp::Datum&quot; routine is made: here the &quot;DFEATURE&quot; at line 10. It also indicates the caller origin: here, the call is made at line 7 of file &quot;demo&quot;.</p>
<p>The special name &quot;global&quot; (without trailing () marker) is used to indicate that the caller is the main script, i.e. there is no calling routine.</p>
<p>Returned values in <b>inv()</b> are traced as &quot;(0.5)&quot; and &quot;(2)&quot;, and not as &quot;0.5&quot; and &quot;2&quot; as one would expect, because the routine was called in non-scalar context (within a print statement).</p> <h2>PROGRAMMING BY CONTRACT</h2> <h3>Introduction</h3>
<p>The Programming by Contract paradigm was introduced by Bertrand Meyer in his <i>Object Oriented Software Construction</i> book, and later implemented natively in the Eiffel language. It is very simple, yet extremely powerful.</p>
<p>Each feature (routine) of a program is viewed externally as a supplier for some service. For instance, the <b>sqrt()</b> routine computes the square root of any positive number. The computation could be verified, but <b>sqrt()</b> probably provides an efficient algorithm for that, and it has already been written and validated.</p>
<p>However, <b>sqrt()</b> is only defined for positive numbers. Giving a negative number to it is not correct. The old way (i.e. in the old days before Programming by Contract was formalized), people implemented that restriction by testing the argument <i>x</i> of <b>sqrt()</b>, and doing so in the routine itself to factorize code. Then, on error, <b>sqrt()</b> would return -1 for instance (which cannot be a valid square root for a real number), and the desired quantity otherwise. The caller had then to check the returned value to determine whether an error had occurred. Here it is easy, but in languages where no out-of-band value such as Perl's &quot;undef&quot; are implemented, it can be quite difficult to both report an error and return a result.</p>
<p>With Programming by Contract, the logic is reversed, and the code is greatly simplified:</p>
<ul> <li>It is up to the caller to always supply a positive value to <b>sqrt()</b>, i.e. to check the value first.</li> <li>In return, <b>sqrt()</b> promises to always return the square root of its argument.</li>
</ul>
<p>What are the benefits of such a gentlemen's agreement? The code of the <b>sqrt()</b> routine is much simpler (meaning fewer bugs) because it does not have to bother with handling the case of negative arguments, since the caller promised to never call with such invalid values. And the code of the caller is at worst as complex as before (one test to check that the argument is positive, against a check for an error code) and at best less complex: if it is known that the value is positive, it doesn't even have to be checked, for instance if it is the result of an <b>abs()</b> call.</p>
<p>But if <b>sqrt()</b> is called with a negative argument, and there's no explicit test in <b>sqrt()</b> to trap the case, what happens if <b>sqrt()</b> is given a negative value, despite a promise never to do so? Well, it's a bug, and it's a bug in the caller, not in the <b>sqrt()</b> routine.</p>
<p>To find those bugs, one usually monitors the assertions (pre- and post-conditions, plus any other assertion in the code, which is both a post-condition for the code above and a pre-condition for the code below, at the same time) during testing. When the product is released, assertions are no longer checked.</p> <h3>Formalism</h3>
<p>Each routine is equipped with a set of pre-conditions and post-conditions. A routine <i>r</i> is therefore defined as:</p>

<pre>  r(x)
    pre-condition
    body
    post-condition
</pre>
<p>The pre- and post-conditions are expressions involving the parameters of r(), here only <i>x</i>, and, for the post-condition, the returned value of r() as well. Conditions satisfying this property are made visible to the clients, and become the routine's <i>contract</i>, which can be written as:</p>
<ul> <li>You, the caller, promise to always call me with my pre-condition satisfied. Failure to do so will be a bug in your code.</li> <li>I promise you, the caller, that my implementation will then perform correctly and that my post-condition will be satisfied. Failure to do so will be a bug in my code.</li>
</ul>
<p>In object-oriented programming, pre- and post-conditions can also use internal attributes of the object, but then become debugging checks that everything happens correctly (in the proper state, the proper order, etc...) and cannot be part of the contract (for external users of the class) since clients cannot check that the pre-condition is true, because it will not have access to the internal attributes.</p>
<p>Furthermore, in object-oriented programming, a redefined feature must <i>weaken</i> the pre-condition of its parent feature and <i>strengthen</i> its post-condition. It can also keep them as-is. To fully understand why, it's best to read Meyer. Intuitively, it's easy to understand why the pre-condition cannot be strengthened, nor why the post-condition cannot be weakened: because of dynamic binding, a caller of r() only has the static type of the object, not its dynamic type. Therefore, it cannot know in advance which of the routines will be called amongst the inheritance tree.</p> <h3>Common Pitfalls</h3>
<ul> <li>Do not write both a pre-condition and a test with the same expression.</li> <li>Never write a pre-condition when trying to validate user input!</li> <li>Never write a test on an argument when failure means an error, use a pre-condition. <p>If a pre-condition is so important that it needs to always be monitored, even within the released product, then &quot;Carp::Datum&quot; provides &quot;VERIFY&quot;, a pre-condition that will always be checked (i.e. never stripped by &quot;Carp::Datum::Strip&quot;). It can be used to protect the external interface of a module against abuse.</p> </li>
</ul> <h3>Implementation</h3>
<p>With Carp::Datum, pre-conditions can be given using &quot;DREQUIRE&quot; or &quot;VERIFY&quot;. Assertions are written with &quot;DASSERT&quot; and post-conditions given by &quot;DENSURE&quot;.</p>
<p>Although all assertions could be expressed with only &quot;DASSERT&quot;, stating whether it's a pre-condition with &quot;DREQUIRE&quot; also has a commentary value for the reader. Moreover, one day, there might be an automatic tool to extract the pre- and post-conditions of all the routines for documentation purposes, and if all assertions are called &quot;DASSERT&quot;, the tool will have a hard time figuring out which is what.</p>
<p>Moreover, remember that a pre-condition failure <i>always</i> means a bug in the caller, whilst other assertion failures means a bug near the place of failure. If only for that, it's worth making the distinction.</p> <h2>INTERFACE</h2> <h3>Control Flow</h3>
<dl> 
<dt>DFEATURE my $f_, <i>optional comment</i></dt> 
<dd>This statement marks the very top of any routine. Do not omit the &quot;my&quot; which is very important to ensure that what is going to be stored in the lexically scoped $f_ variable will be destroyed when the routine ends. Any name can be used for that lexical, but $f_ is recommended because it is both unlikely to conflict with any real variable and short. <p>The <i>optional comment</i> part will be printed in the logs at routine entry time, and can be used to flag object constructors, for instance, for easier grep'ing in the logs afterwards.</p> </dd> 
<dt>return DVOID</dt> 
<dd>This can be used in place of an ordinary &quot;return&quot; from a routine. It allows tracing of the return statement.</dd> 
<dt>return DVAL <i>scalar</i></dt> 
<dd>Use this form when returning something in scalar context. Do not put any parentheses around <i>scalar</i>, or it will be incorrectly stripped by &quot;Carp::Datum::Strip&quot;. Examples:  <pre>    return DVAL 5;                      # OK
    return DVAL ($a == 1) ? 2 : 4;      # WRONG (has parenthesis)
    return DVAL (1, 2, 4);              # WRONG (and will return 4)
    my $x = ($a == 1) ? 2 : 4;
    return DVAL $x;                     # OK
    return DVAL &amp;foo();                 # Will be traced as array context
    </pre> <p>Using DVAL allows tracing of the returned value.</p> </dd> 
<dt>return DARY (<i>list</i>)</dt> 
<dd>Use this form when returning something in list context. Using DARY allows tracing of the returned values.  <pre>    return DARY @x;
    </pre> <p>If a routine returns something different depending on its calling context, then write:</p>  <pre>    return DARY @x if wantarray;
    return DVAL $x;
    </pre> <p>Be very careful with that, otherwise the program will behave differently when the &quot;DARY&quot; and &quot;DVAL&quot; tokens are stripped by &quot;Carp::Datum::Strip&quot;, thereby raising subtle bugs.</p> </dd>
</dl> <h3>Programming by Contract</h3>
<dl> 
<dt>&quot;DREQUIRE&quot; <i>expr</i>, <i>tag</i></dt> 
<dd>Specify a pre-condition <i>expr</i>, along with a <i>tag</i> that will be printed whenever the pre-condition fails, i.e. when <i>expr</i> evaluates to false. The <i>tag</i> string may be used to dump faulty values, for instance:  <pre>    DREQUIRE $x &gt; 0, &quot;x = $x positive&quot;;
    </pre> <p>The <i>tag</i> is optional and may be left off.</p> </dd> 
<dt>&quot;VERIFY&quot; <i>expr</i>, <i>tag</i></dt> 
<dd>This is really the same as &quot;DREQUIRE&quot;, except that it will not be stripped by &quot;Carp::Datum::Strip&quot; and that it will always be monitored and cause a fatal error, whatever dynamic configuration is setup.</dd> 
<dt>&quot;DENSURE&quot; <i>expr</i>, <i>tag</i></dt> 
<dd>Specify a post-condition <i>expr</i>, along with an optional <i>tag</i> that will be printed whenever the post-condition fails, i.e. when <i>expr</i> evaluates to false.</dd> 
<dt>&quot;DASSERT&quot; <i>expr</i>, <i>tag</i></dt> 
<dd>Specify an assertion <i>expr</i>, and an optional <i>tag</i> printed when <i>expr</i> evaluates to false.</dd>
</dl> <h3>Tracing</h3>
<p>Tracing is ensured by the &quot;DTRACE&quot; routine, which is never stripped. When &quot;Carp::Datum&quot; is off, traces are redirected to &quot;Log::Agent&quot; (then channel depends on the level of the trace).</p>
<p>The following forms can be used, from the simpler to the more complex:</p>

<pre>    DTRACE &quot;the variable x+1 is &quot;, $x + 1, &quot; and y is $y&quot;;
    DTRACE TRC_WARNING, &quot;a warning message&quot;;
    DTRACE { -level =&gt; TRC_CRITICAL, -marker =&gt; &quot;##&quot; }, &quot;very critical&quot;;
</pre>
<p>The first call emits a trace at the &quot;TRC_DEBUG&quot; level, by default. The second call emits a warning at the &quot;TRC_WARNING&quot; level, and the last call emits a &quot;TRC_CRITICAL&quot; message prefixed with a marker.</p>
<p>Markers are 2-char strings emitted in the very first columns of the debugging output, and can be used to put emphasis on specifice messages. Internally, &quot;Carp::Datum&quot; and &quot;Log::Agent&quot; use the following markers:</p>

<pre>    !!    assertion failure and stack trace
    **    critical errors, fatal if not trapped by eval {}
    &gt;&gt;    a message emitted via a Log::Agent routine, not DTRACE
</pre>
<p>The table below lists the available &quot;TRC_&quot; levels defined by &quot;Carp::Datum&quot;, and how they remap to &quot;Log::Agent&quot; routines when &quot;Carp::Datum&quot; is off:</p>

<pre>     Carp::Datum     Log::Agent
    -------------   -------------
    TRC_EMERGENCY   logdie
    TRC_ALERT       logerr
    TRC_CRITICAL    logerr
    TRC_ERROR       logerr
    TRC_WARNING     logwarn
    TRC_NOTICE      logsay
    TRC_INFO        logtrc &quot;info&quot;
    TRC_DEBUG       logtrc &quot;debug&quot;
</pre>
<p>If an application does not configure &quot;Log::Agent&quot; specifically, all the calls map nicely to perl's native routines (die, warn and print).</p> <h3>Convenience Routines</h3>
<dl> 
<dt>&quot;equiv&quot; <i>expr1</i>, <i>expr2</i></dt> 
<dd>Returns true when both <i>expr1</i> and <i>expr2</i> have the same truth value, whether they are both true or both false.</dd> 
<dt>&quot;implies&quot; <i>expr1</i>, <i>expr2</i></dt> 
<dd>Returns the truth value of <i>expr1</i> implies <i>expr2</i>, which is the same as:  <pre>    !expr1 || expr2
    </pre> <p>It is always true except when <i>expr1</i> is true and <i>expr2</i> is false.</p> <p>Warning: this is function, not a macro. That is to say, both arguments are evaluated, and there is no short-circuit when <i>expr1</i> is false.</p> </dd>
</dl> <h2>DEBUG CONFIGURATION</h2> <h3>Global Switch on/off</h3>
<p>The &quot;Carp::Datum&quot; module can be turned on/off. This indication must be included when the module is imported in the main program as followed:</p>

<pre> # In application's main
 use Carp::Datum qw(:all on);      # to turn on
 use Carp::Datum qw(:all off);     # to turn off
</pre>
<p>When &quot;Carp::Datum&quot; is turned off, most of the specific functions (DFEATURE, ...) continue to be invoked during the program execution but they return immediately. In details, all the tracing functions are disconnected, the contracts (DASSERT, DREQUIRE, DENSURE) continue to be verified: assertion failure will stop the program.</p>
<p>That leads to a tiny perfomance loss when running production release. But, the delivered code keeps the possibility to be easily debugged. If the performance would be problematic in a production release, there is a stripper program available that can extract all the &quot;Carp::Datum&quot; calls from a source file. (see Carp::Datum::Strip).</p>
<p>To turn on/off debugging according to an environment variable, the module can be imported like the following:</p>

<pre> # In application's main
 use Carp::Datum (&quot;:all&quot;, $ENV{DATUM});
 # as a preamble to the program execution 
 # in your favorite shell (here /bin/ksh)
 export DATUM=on        # to turn on
 export DATUM=off       # to turn off
</pre> <h3>Dynamic Configuration</h3>
<p>The dynamic configuration is loaded when the &quot;DLOAD_CONFIG&quot; function is invoked in the main program. The function signature passes either a filename or directly a string (or both).</p>

<pre> DLOAD_CONFIG(-file =&gt; &quot;./debug.cf&quot;)  # filename
  - or -
 DLOAD_CONFIG(-config =&gt; &lt;&lt;EOM);      # string
 routine &quot;show_inv&quot; {
     all(yes);
     flow(no);
     trace(no);
     return(no);
 }
 EOM
</pre>
<p>The syntax used in the file or the one of the config string is described in Carp::Datum::Cfg.</p>
<p>The dynamic setting allows one to filter the debug traces when running. For instance, one can enforce a routine to be silent.</p>
<p>As an important note, the dynamic configuration is effective only when the global debug switch is turned on.</p> <h2>LIMITATIONS</h2>
<p>It's not possible to insert tracing hooks like &quot;DFEATURE&quot; or &quot;DVAL&quot; in stringification overloading routines. For &quot;DFEATURE&quot;, that is because the argument list might be dumped, and printing $self will re-invoke the stringification routine recursively. For &quot;DVAL&quot;, this is implied by the fact that there cannot be any &quot;DFEATURE&quot; in the routine, hence &quot;DVAL&quot; cannot be used.</p> <h2>BUGS</h2>
<p>Please report any bugs to the current maintainer.</p> <h2>HISTORY AND CREDITS</h2>
<p>The seed of the &quot;Carp::Datum&quot; module started to grow in 1996 when Raphael Manfredi and Christophe Dehaudt were involved in a tricky project involving kernel environment. It was Christophe's first experience with <i>Programming By Contract</i> principles. Raphael was already familiar with the concept due to his participation in the development of the Eiffel compiler.</p>
<p>Written in C, the first release was based on pre-processor macros. It already distinguished the pre-conditions, post-conditions and assertions. Also included were the concepts of dynamic configuration and flow tracing. The benefit of this lonely include file was very important since the final integration was very short and, since then, there has been no major bug reported on the delivered product.</p>
<p>Based on this first success, they leveraged the techniques for developments in C++. The debug module was upgraded with the necessary notions required for true OO programming in C++.</p>
<p>The Perl module was produced in 2000, when Raphael and Christophe needed for Perl the same powerful support that they had initiated a few years prior. Before the first official release in spring 2001, they developed several other Perl modules and applications (mainly related to CGI programming) that were powered by &quot;Carp::Datum&quot;. Some of them have also been published in CPAN directory (for instance: &quot;CGI::Mxscreen&quot;).</p> <h2>AUTHORS</h2>
<p>Christophe Dehaudt and Raphael Manfredi are the original authors.</p>
<p>Send bug reports, hints, tips, suggestions to Dave Hoover at &lt;squirrel@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>Carp::Datum::Cfg</b>(3), <b>Carp::Datum::MakeMaker</b>(3), <b>Carp::Datum::Strip</b>(3), <b>Log::Agent</b>(3).</p>
