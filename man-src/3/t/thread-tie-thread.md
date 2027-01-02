---
title: "Thread::Tie::Thread(3)"
name: "thread-tie-thread"
section: "3"
letter: "t"
url: "/docs/linux/man/3-thread-tie-thread/"
description: "Thread::Tie::Thread – create threads for tied variables"
---

<p>Thread::Tie::Thread – create threads for tied variables</p> <h2>SYNOPSIS</h2>
<pre><code>    use Thread::Tie; # use as early as possible for maximum memory savings
    my $tiethread = Thread::Tie::Thread-&gt;new;
    tie stuff, 'Thread::Tie', {thread =&gt; $thread};
    my $tid = $tiethread-&gt;tid;        # thread id of tied thread
    my $thread = $tiethread-&gt;thread;  # actual "threads" thread
    $tiethread-&gt;shutdown;             # shut down specific thread</code></pre><h2>DESCRIPTION</h2>
<pre>                  *** A note of CAUTION ***
 This module only functions on Perl versions 5.8.0 and later.
 And then only when threads are enabled with -Dusethreads.  It
 is of no use with any version of Perl before 5.8.0 or without
 threads enabled.
                  *************************
</pre>
<p>The Thread::Tie::Thread module is a helper class for the Thread::Tie module. It is used to create the thread in which the actual code, to which variables are tied with the Thread::Tie class, is located.</p>
<p>Please see the documentation of the Thread::Tie module for more information.</p> <h2>CLASS METHODS</h2>
<p>There is only one class method.</p> <h3>new</h3>
<pre> my $tiethread = Thread::Tie::Thread-&gt;new;
</pre>
<p>The &quot;new&quot; class method returns an instantiated object that can be specified with the &quot;thread&quot; field when <b>tie()</b>ing a variable.</p> <h2>OBJECT METHODS</h2>
<p>The following object methods are available for the instantiated Thread::Tie::Thread object.</p> <h3>tid</h3>
<pre> my $tid = $tiethread-&gt;tid;
</pre>
<p>The &quot;tid&quot; object method returns the thread id of the actual threads thread that is being used.</p> <h3>thread</h3>
<pre> my $thread = $tiethread-&gt;thread;
</pre>
<p>The &quot;thread&quot; object method returns the actual threads thread object that is being used.</p> <h2>OPTIMIZATIONS</h2>
<p>This module uses AutoLoader to reduce memory and CPU usage. This causes subroutines only to be compiled in a thread when they are actually needed at the expense of more CPU when they need to be compiled. Simple benchmarks however revealed that the overhead of the compiling single routines is not much more (and sometimes a lot less) than the overhead of cloning a Perl interpreter with a lot of subroutines pre-loaded.</p> <h2>AUTHOR</h2>
<p>Elizabeth Mattijsen, &lt;liz@dijkmat.nl&gt;.</p>
<p>maintained by LNATION &lt;email@lnation.org&gt;</p>
<p>Please report bugs to &lt;email@lnation.org&gt;&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2003 Elizabeth Mattijsen &lt;liz@dijkmat.nl&gt;. 2019 - 2025 LNATION &lt;email@lnation.org&gt; All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Thread::Tie, threads, AutoLoader.</p>
