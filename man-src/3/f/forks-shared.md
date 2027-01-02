---
title: "forks::shared(3)"
name: "forks-shared"
section: "3"
letter: "f"
url: "/docs/linux/man/3-forks-shared/"
description: "forks::shared – drop-in replacement for Perl threads::shared with forks()"
---

<p>forks::shared – drop-in replacement for Perl threads::shared with forks()</p> <h2>SYNOPSIS</h2>
<pre><code>  use forks;
  use forks::shared;
  my $variable : shared;
  my @array    : shared;
  my %hash     : shared;
  share( $variable );
  share( @array );
  share( %hash );
  $variable = shared_clone($non_shared_ref_value);
  $variable = shared_clone({'foo' =&gt; [qw/foo bar baz/]});
  lock( $variable );
  cond_wait( $variable );
  cond_wait( $variable, $lock_variable );
  cond_timedwait( $variable, abs time );
  cond_timedwait( $variable, abs time, $lock_variable );
  cond_signal( $variable );
  cond_broadcast( $variable );
  
  bless( $variable, class name );
  
  # Enable deadlock detection and resolution
  use forks::shared deadlock =&gt; {
    detect =&gt; 1,
    resolve =&gt; 1
  );
  # or
  threads::shared-&gt;set_deadlock_option(
    detect  =&gt; 1,
    resolve =&gt; 1
  );</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;forks::shared&quot; pragma allows a developer to use shared variables with threads (implemented with the &quot;forks&quot; pragma) without having to have a threaded perl, or to even run 5.8.0 or higher.</p>
<p>&quot;forks::shared&quot; is currently API compatible with CPAN threads::shared version 1.05.</p> <h2>EXPORT</h2>
<p>&quot;share&quot;, &quot;shared_clone&quot;, &quot;cond_wait&quot;, &quot;cond_timedwait&quot;, &quot;cond_signal&quot;, &quot;cond_broadcast&quot;, &quot;is_shared&quot;, &quot;bless&quot;</p>
<p>See &quot;EXPORT&quot; in threads::shared for more information.</p> <h2>OBJECTS</h2>
<p>forks::shared exports a version of <b>bless()</b> that works on shared objects, such that blessings propagate across threads. See threads::shared for usage information and the forks test suite for additional examples.</p> <h2>EXTRA FEATURES</h2> <h3>Deadlock detection and resolution</h3>
<p>In the interest of helping programmers debug one of the most common bugs in threaded application software, forks::shared supports a full deadlock detection and resolution engine.</p>
<p><i>Automated detection and resolution</i></p>
<p>There are two ways to enable these features: either at import time in a use statement, such as:</p>

<pre>    use forks::shared deadlock =&gt; { OPTIONS }
</pre>
<p>or during runtime as a class method call to &quot;set_deadlock_option&quot;, like:</p>

<pre>    forks::shared-&gt;set_deadlock_option( OPTIONS );
    #or
    threads::shared-&gt;set_deadlock_option( OPTIONS );
</pre>
<p>where &quot;OPTIONS&quot; may be a combination of any of the following:</p>

<pre>    detect         =&gt; 1 (enable) or 0 (disable)
    period         =&gt; number of seconds between asynchronous polls
    resolve        =&gt; 1 (enable) or 0 (disable)
</pre>
<p>The &quot;detect&quot; option enables deadlock detection. By itself, this option enabled synchronous deadlock detection, which efficiently checks for potential deadlocks at <b>lock()</b> time. If any are detected and warnings are enabled, it will print out details to &quot;STDERR&quot; like the following example:</p>

<pre>    Deadlock detected:
        TID   SV LOCKED   SV LOCKING   Caller
          1           3            4   t/forks06.t at line 41
          2           4            3   t/forks06.t at line 46
</pre>
<p>The &quot;period&quot; option, if set to a value greater than zero, is the number of seconds between asynchronous deadlock detection checks. Asynchronous detection is useful for debugging rare, time-critical race conditions leading to deadlocks that may be masked by the slight time overhead introduced by synchronous detection on each <b>lock()</b> call. Overall, it is less CPU intensive than synchronous deadlock detection.</p>
<p>The &quot;resolve&quot; option enables auto-termination of one thread in each deadlocked thread pair that has been detected. As with the &quot;detect&quot; option, &quot;resolve&quot; prints out the action it performs to STDERR, if warnings are enabled. <b>NOTE</b>: &quot;resolve&quot; uses SIGKILL to break deadlocks, so this feature should not be used in environments where stability of the rest of your application may be adversely affected by process death in this manner.</p>
<p>For example:</p>

<pre>    use forks;
    use forks::shared
        deadlock =&gt; {detect=&gt; 1, resolve =&gt; 1};
</pre>
<p><i>Manual detection</i></p>
<p>If you wish to check for deadlocks without enabling automated deadlock detection, forks provides an additonal thread object method,</p>

<pre>    $thr-&gt;is_deadlocked()
</pre>
<p>that reports whether the thread in question is currently deadlocked. This method may be used in conjunction with the &quot;resolve&quot; deadlock option to auto-terminate offending threads.</p> <h3>Splice on shared array</h3>
<p>As of at least threads::shared 1.05, the splice function has not been implememted for arrays; however, forks::shared fully supports splice on shared arrays.</p> <h3><b>share()</b> doesn't lose value for arrays and hashes</h3>
<p>In the standard Perl threads implementation, arrays and hashes are re-initialized when they become shared (with the <b>share()</b>) function. The <b>share()</b> function of forks::shared does <b>not</b> initialize arrays and hashes when they become shared with the <b>share()</b> function.</p>
<p>This <b>could</b> be considered a bug in the standard Perl implementation. In any case this is an inconsistency of the behaviour of threads.pm and forks.pm.</p>
<p>If you do not have a natively threaded perl and you have installed and are using forks in &quot;threads.pm&quot; override mode (where &quot;use threads&quot; loads forks.pm), then this module will explicitly emulate the behavior of standard threads::shared and lose value for arrays and hashes with <b>share()</b>. Additionally, array splice function will become a no-op with a warning.</p>
<p>You may also enable this mode by setting the environment variable &quot;THREADS_NATIVE_EMULATION&quot; to a true value before running your script. See &quot;Native threads 'to-the-letter' emulation mode&quot; in forks for more information.</p> <h2>CAVIATS</h2>
<p>Some caveats that you need to be aware of.</p>
<dl> 
<dt>Storing CODE refs in shared variables</dt> 
<dd>Since forks::shared requires Storable to serialize shared data structures, storing CODE refs in shared variables is not enabled by default (primarily for security reasons). <p>If need share CODE refs between threads, the minimum you must do before storing CODE refs is:</p>  <pre>    $Storable::Deparse = $Storable::Eval = 1;
    </pre> <p>See &quot;CODE_REFERENCES&quot; in Storable for detailed information, including potential security risks and ways to protect yourself against them.</p> </dd> 
<dt>test-suite exits in a weird way</dt> 
<dd>Although there are no errors in the test-suite, the test harness sometimes thinks there is something wrong because of an unexpected <b>exit()</b> value. This is an issue with Test::More's END block, which wasn't designed to co-exist with a threads environment and forked processes. Hopefully, that module will be patched in the future, but for now, the warnings are harmless and may be safely ignored.</dd>
</dl> <h2>CURRENT AUTHOR AND MAINTAINER</h2>
<p>Eric Rybski &lt;rybskej@yahoo.com&gt;. Please send all module inquries to me.</p> <h2>ORIGINAL AUTHOR</h2>
<p>Elizabeth Mattijsen, &lt;liz@dijkmat.nl&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) <br/> 2005-2014 Eric Rybski &lt;rybskej@yahoo.com&gt;, <br/> 2002-2004 Elizabeth Mattijsen &lt;liz@dijkmat.nl&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>threads::shared, forks, forks::BerkeleyDB::shared.</p>
