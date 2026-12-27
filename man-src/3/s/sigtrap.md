---
title: "sigtrap(3)"
name: "sigtrap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sigtrap/"
description: "sigtrap – Perl pragma to enable simple signal handling"
---

<p>sigtrap – Perl pragma to enable simple signal handling</p> <h2>SYNOPSIS</h2>
<pre><code>    use sigtrap;
    use sigtrap qw(stack-trace old-interface-signals);  # equivalent
    use sigtrap qw(BUS SEGV PIPE ABRT);
    use sigtrap qw(die INT QUIT);
    use sigtrap qw(die normal-signals);
    use sigtrap qw(die untrapped normal-signals);
    use sigtrap qw(die untrapped normal-signals
                    stack-trace any error-signals);
    use sigtrap 'handler' =&gt; \&amp;my_handler, 'normal-signals';
    use sigtrap qw(handler my_handler normal-signals
                    stack-trace error-signals);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sigtrap</b> pragma is a simple interface to installing signal handlers. You can have it install one of two handlers supplied by <b>sigtrap</b> itself (one which provides a Perl stack trace and one which simply die()s), or alternately you can supply your own handler for it to install. It can be told only to install a handler for signals which are either untrapped or ignored. It has three lists of signals to trap, plus you can supply your own list of signals.</p>
<p>The arguments passed to the &quot;use&quot; statement which invokes <b>sigtrap</b> are processed in order. When a signal name or the name of one of <b>sigtrap</b>'s signal lists is encountered a handler is immediately installed, when an option is encountered it affects subsequently installed handlers.</p> <h2>OPTIONS</h2> <h3>SIGNAL HANDLERS</h3>
<p>These options affect which handler will be used for subsequently installed signals.</p>
<dl> 
<dt><b>stack-trace</b></dt> 
<dd>The handler used for subsequently installed signals outputs a Perl stack trace to STDERR and then tries to dump core. This is the default signal handler.</dd> 
<dt><b>die</b></dt> 
<dd>The handler used for subsequently installed signals calls &quot;die&quot; (actually &quot;croak&quot;) with a message indicating which signal was caught.</dd> 
<dt><b>handler</b> <i>your-handler</i></dt> 
<dd><i>your-handler</i> will be used as the handler for subsequently installed signals. <i>your-handler</i> can be any value which is valid as an assignment to an element of %SIG. See perlvar for examples of handler functions.</dd>
</dl> <h3>SIGNAL LISTS</h3>
<p><b>sigtrap</b> has a few built-in lists of signals to trap. They are:</p>
<dl> 
<dt><b>normal-signals</b></dt> 
<dd>These are the signals which a program might normally expect to encounter and which by default cause it to terminate. They are HUP, INT, PIPE and TERM.</dd> 
<dt><b>error-signals</b></dt> 
<dd>These signals usually indicate a serious problem with the Perl interpreter or with your script. They are ABRT, BUS, EMT, FPE, ILL, QUIT, SEGV, SYS and TRAP.</dd> 
<dt><b>old-interface-signals</b></dt> 
<dd>These are the signals which were trapped by default by the old <b>sigtrap</b> interface, they are ABRT, BUS, EMT, FPE, ILL, PIPE, QUIT, SEGV, SYS, TERM, and TRAP. If no signals or signals lists are passed to <b>sigtrap</b>, this list is used.</dd>
</dl>
<p>For each of these three lists, the collection of signals set to be trapped is checked before trapping; if your architecture does not implement a particular signal, it will not be trapped but rather silently ignored.</p> <h3>OTHER</h3>
<dl> 
<dt><b>untrapped</b></dt> 
<dd>This token tells <b>sigtrap</b> to install handlers only for subsequently listed signals which aren't already trapped or ignored.</dd> 
<dt><b>any</b></dt> 
<dd>This token tells <b>sigtrap</b> to install handlers for all subsequently listed signals. This is the default behavior.</dd> 
<dt><i>signal</i></dt> 
<dd>Any argument which looks like a signal name (that is, &quot;/^[A-Z][A-Z0-9]*$/&quot;) indicates that <b>sigtrap</b> should install a handler for that name.</dd> 
<dt><i>number</i></dt> 
<dd>Require that at least version <i>number</i> of <b>sigtrap</b> is being used.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Provide a stack trace for the old-interface-signals:</p>

<pre>    use sigtrap;
</pre>
<p>Ditto:</p>

<pre>    use sigtrap qw(stack-trace old-interface-signals);
</pre>
<p>Provide a stack trace on the 4 listed signals only:</p>

<pre>    use sigtrap qw(BUS SEGV PIPE ABRT);
</pre>
<p>Die on INT or QUIT:</p>

<pre>    use sigtrap qw(die INT QUIT);
</pre>
<p>Die on HUP, INT, PIPE or TERM:</p>

<pre>    use sigtrap qw(die normal-signals);
</pre>
<p>Die on HUP, INT, PIPE or TERM, except don't change the behavior for signals which are already trapped or ignored:</p>

<pre>    use sigtrap qw(die untrapped normal-signals);
</pre>
<p>Die on receipt one of any of the <b>normal-signals</b> which is currently <b>untrapped</b>, provide a stack trace on receipt of <b>any</b> of the <b>error-signals</b>:</p>

<pre>    use sigtrap qw(die untrapped normal-signals
                    stack-trace any error-signals);
</pre>
<p>Install <b>my_handler()</b> as the handler for the <b>normal-signals</b>:</p>

<pre>    use sigtrap 'handler', \&amp;my_handler, 'normal-signals';
</pre>
<p>Install <b>my_handler()</b> as the handler for the normal-signals, provide a Perl stack trace on receipt of one of the error-signals:</p>

<pre>    use sigtrap qw(handler my_handler normal-signals
                    stack-trace error-signals);
</pre>
