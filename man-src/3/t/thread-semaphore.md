---
title: "Thread::Semaphore(3)"
name: "thread-semaphore"
section: "3"
letter: "t"
url: "/docs/linux/man/3-thread-semaphore/"
description: "Thread::Semaphore – Thread-safe semaphores"
---

<p>Thread::Semaphore – Thread-safe semaphores</p> <h2>VERSION</h2>
<p>This document describes Thread::Semaphore version 2.13</p> <h2>SYNOPSIS</h2>
<pre><code>    use Thread::Semaphore;
    my $s = Thread::Semaphore-&gt;new();
    $s-&gt;down();   # Also known as the semaphore P operation.
    # The guarded section is here
    $s-&gt;up();     # Also known as the semaphore V operation.
    # Decrement the semaphore only if it would immediately succeed.
    if ($s-&gt;down_nb()) {
        # The guarded section is here
        $s-&gt;up();
    }
    # Forcefully decrement the semaphore even if its count goes below 0.
    $s-&gt;down_force();
    # The default value for semaphore operations is 1
    my $s = Thread::Semaphore-&gt;new($initial_value);
    $s-&gt;down($down_value);
    $s-&gt;up($up_value);
    if ($s-&gt;down_nb($down_value)) {
        ...
        $s-&gt;up($up_value);
    }
    $s-&gt;down_force($down_value);</code></pre><h2>DESCRIPTION</h2>
<p>Semaphores provide a mechanism to regulate access to resources. Unlike locks, semaphores aren't tied to particular scalars, and so may be used to control access to anything you care to use them for.</p>
<p>Semaphores don't limit their values to zero and one, so they can be used to control access to some resource that there may be more than one of (e.g., filehandles). Increment and decrement amounts aren't fixed at one either, so threads can reserve or return multiple resources at once.</p> <h2>METHODS</h2>
<dl> 
<dt>-&gt;<b>new()</b></dt> 
 
<dt>-&gt;new(NUMBER)</dt> 
<dd>&quot;new&quot; creates a new semaphore, and initializes its count to the specified number (which must be an integer). If no number is specified, the semaphore's count defaults to 1.</dd> 
<dt>-&gt;<b>down()</b></dt> 
 
<dt>-&gt;down(NUMBER)</dt> 
<dd>The &quot;down&quot; method decreases the semaphore's count by the specified number (which must be an integer &gt;= 1), or by one if no number is specified. <p>If the semaphore's count would drop below zero, this method will block until such time as the semaphore's count is greater than or equal to the amount you're &quot;down&quot;ing the semaphore's count by.</p> <p>This is the semaphore &quot;P operation&quot; (the name derives from the Dutch word &quot;pak&quot;, which means &quot;capture&quot; -- the semaphore operations were named by the late Dijkstra, who was Dutch).</p> </dd> 
<dt>-&gt;<b>down_nb()</b></dt> 
 
<dt>-&gt;down_nb(NUMBER)</dt> 
<dd>The &quot;down_nb&quot; method attempts to decrease the semaphore's count by the specified number (which must be an integer &gt;= 1), or by one if no number is specified. <p>If the semaphore's count would drop below zero, this method will return <i>false</i>, and the semaphore's count remains unchanged. Otherwise, the semaphore's count is decremented and this method returns <i>true</i>.</p> </dd> 
<dt>-&gt;<b>down_force()</b></dt> 
 
<dt>-&gt;down_force(NUMBER)</dt> 
<dd>The &quot;down_force&quot; method decreases the semaphore's count by the specified number (which must be an integer &gt;= 1), or by one if no number is specified. This method does not block, and may cause the semaphore's count to drop below zero.</dd> 
<dt>-&gt;down_timed(TIMEOUT)</dt> 
 
<dt>-&gt;down_timed(TIMEOUT, NUMBER)</dt> 
<dd>The &quot;down_timed&quot; method attempts to decrease the semaphore's count by 1 or by the specified number within the specified timeout period given in seconds (which must be an integer &gt;= 0). <p>If the semaphore's count would drop below zero, this method will block until either the semaphore's count is greater than or equal to the amount you're &quot;down&quot;ing the semaphore's count by, or until the timeout is reached.</p> <p>If the timeout is reached, this method will return <i>false</i>, and the semaphore's count remains unchanged. Otherwise, the semaphore's count is decremented and this method returns <i>true</i>.</p> </dd> 
<dt>-&gt;<b>up()</b></dt> 
 
<dt>-&gt;up(NUMBER)</dt> 
<dd>The &quot;up&quot; method increases the semaphore's count by the number specified (which must be an integer &gt;= 1), or by one if no number is specified. <p>This will unblock any thread that is blocked trying to &quot;down&quot; the semaphore if the &quot;up&quot; raises the semaphore's count above the amount that the &quot;down&quot; is trying to decrement it by. For example, if three threads are blocked trying to &quot;down&quot; a semaphore by one, and another thread &quot;up&quot;s the semaphore by two, then two of the blocked threads (which two is indeterminate) will become unblocked.</p> <p>This is the semaphore &quot;V operation&quot; (the name derives from the Dutch word &quot;vrij&quot;, which means &quot;release&quot;).</p> </dd>
</dl> <h2>NOTES</h2>
<p>Semaphores created by Thread::Semaphore can be used in both threaded and non-threaded applications. This allows you to write modules and packages that potentially make use of semaphores, and that will function in either environment.</p> <h2>SEE ALSO</h2>
<p>Thread::Semaphore on MetaCPAN: &lt;https://metacpan.org/release/Thread-Semaphore&gt;</p>
<p>Code repository for CPAN distribution: &lt;https://github.com/Dual-Life/Thread-Semaphore&gt;</p>
<p>threads, threads::shared</p>
<p>Sample code in the <i>examples</i> directory of this distribution on CPAN.</p> <h2>MAINTAINER</h2>
<p>Jerry D. Hedden, &lt;jdhedden AT cpan DOT org&gt;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
