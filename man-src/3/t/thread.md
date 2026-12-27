---
title: "Thread(3)"
name: "thread"
section: "3"
letter: "t"
url: "/docs/linux/man/3-thread/"
description: "Thread – Manipulate threads in Perl (for old code only)"
---

<p>Thread – Manipulate threads in Perl (for old code only)</p> <h2>DEPRECATED</h2>
<p>The &quot;Thread&quot; module served as the frontend to the old-style thread model, called <i>5005threads</i>, that was introduced in release 5.005. That model was deprecated, and has been removed in version 5.10.</p>
<p>For old code and interim backwards compatibility, the &quot;Thread&quot; module has been reworked to function as a frontend for the new interpreter threads (<i>ithreads</i>) model. However, some previous functionality is not available. Further, the data sharing models between the two thread models are completely different, and anything to do with data sharing has to be thought differently. With <i>ithreads</i>, you must explicitly share() variables between the threads.</p>
<p>You are strongly encouraged to migrate any existing threaded code to the new model (i.e., use the &quot;threads&quot; and &quot;threads::shared&quot; modules) as soon as possible.</p> <h2>HISTORY</h2>
<p>In Perl 5.005, the thread model was that all data is implicitly shared, and shared access to data has to be explicitly synchronized. This model is called <i>5005threads</i>.</p>
<p>In Perl 5.6, a new model was introduced in which all data is thread local and shared access to data has to be explicitly declared. This model is called <i>ithreads</i>, for &quot;interpreter threads&quot;.</p>
<p>In Perl 5.6, the <i>ithreads</i> model was not available as a public API; only as an internal API that was available for extension writers, and to implement <b>fork()</b> emulation on Win32 platforms.</p>
<p>In Perl 5.8, the <i>ithreads</i> model became available through the &quot;threads&quot; module, and the <i>5005threads</i> model was deprecated.</p>
<p>In Perl 5.10, the <i>5005threads</i> model was removed from the Perl interpreter.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Thread qw(:DEFAULT async yield);
    my $t = Thread-&gt;new(\&amp;start_sub, @start_args);
    $result = $t-&gt;join;
    $t-&gt;detach;
    if ($t-&gt;done) {
        $t-&gt;join;
    }
    if($t-&gt;equal($another_thread)) {
        # ...
    }
    yield();
    my $tid = Thread-&gt;self-&gt;tid;
    lock($scalar);
    lock(@array);
    lock(%hash);
    my @list = Thread-&gt;list;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Thread&quot; module provides multithreading support for Perl.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$thread = Thread-&gt;new(\&amp;start_sub)</dt> 
 
<dt>$thread = Thread-&gt;new(\&amp;start_sub, LIST)</dt> 
<dd>&quot;new&quot; starts a new thread of execution in the referenced subroutine. The optional list is passed as parameters to the subroutine. Execution continues in both the subroutine and the code after the &quot;new&quot; call. <p>&quot;Thread-&gt;new&quot; returns a thread object representing the newly created thread.</p> </dd> 
<dt>lock VARIABLE</dt> 
<dd>&quot;lock&quot; places a lock on a variable until the lock goes out of scope. <p>If the variable is locked by another thread, the &quot;lock&quot; call will block until it's available. &quot;lock&quot; is recursive, so multiple calls to &quot;lock&quot; are safe--the variable will remain locked until the outermost lock on the variable goes out of scope.</p> <p>Locks on variables only affect &quot;lock&quot; calls--they do <i>not</i> affect normal access to a variable. (Locks on subs are different, and covered in a bit.) If you really, <i>really</i> want locks to block access, then go ahead and tie them to something and manage this yourself. This is done on purpose. While managing access to variables is a good thing, Perl doesn't force you out of its living room...</p> <p>If a container object, such as a hash or array, is locked, all the elements of that container are not locked. For example, if a thread does a &quot;lock @a&quot;, any other thread doing a lock($a[12]) won't block.</p> <p>Finally, &quot;lock&quot; will traverse up references exactly <i>one</i> level. lock(\$a) is equivalent to lock($a), while lock(\\$a) is not.</p> </dd> 
<dt>async BLOCK;</dt> 
<dd>&quot;async&quot; creates a thread to execute the block immediately following it. This block is treated as an anonymous sub, and so must have a semi-colon after the closing brace. Like &quot;Thread-&gt;new&quot;, &quot;async&quot; returns a thread object.</dd> 
<dt>Thread-&gt;self</dt> 
<dd>The &quot;Thread-&gt;self&quot; function returns a thread object that represents the thread making the &quot;Thread-&gt;self&quot; call.</dd> 
<dt>Thread-&gt;list</dt> 
<dd>Returns a list of all non-joined, non-detached Thread objects.</dd> 
<dt>cond_wait VARIABLE</dt> 
<dd>The &quot;cond_wait&quot; function takes a <b>locked</b> variable as a parameter, unlocks the variable, and blocks until another thread does a &quot;cond_signal&quot; or &quot;cond_broadcast&quot; for that same locked variable. The variable that &quot;cond_wait&quot; blocked on is relocked after the &quot;cond_wait&quot; is satisfied. If there are multiple threads &quot;cond_wait&quot;ing on the same variable, all but one will reblock waiting to re-acquire the lock on the variable. (So if you're only using &quot;cond_wait&quot; for synchronization, give up the lock as soon as possible.)</dd> 
<dt>cond_signal VARIABLE</dt> 
<dd>The &quot;cond_signal&quot; function takes a locked variable as a parameter and unblocks one thread that's &quot;cond_wait&quot;ing on that variable. If more than one thread is blocked in a &quot;cond_wait&quot; on that variable, only one (and which one is indeterminate) will be unblocked. <p>If there are no threads blocked in a &quot;cond_wait&quot; on the variable, the signal is discarded.</p> </dd> 
<dt>cond_broadcast VARIABLE</dt> 
<dd>The &quot;cond_broadcast&quot; function works similarly to &quot;cond_signal&quot;. &quot;cond_broadcast&quot;, though, will unblock <b>all</b> the threads that are blocked in a &quot;cond_wait&quot; on the locked variable, rather than only one.</dd> 
<dt>yield</dt> 
<dd>The &quot;yield&quot; function allows another thread to take control of the CPU. The exact results are implementation-dependent.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>join</dt> 
<dd>&quot;join&quot; waits for a thread to end and returns any values the thread exited with. &quot;join&quot; will block until the thread has ended, though it won't block if the thread has already terminated. <p>If the thread being &quot;join&quot;ed &quot;die&quot;d, the error it died with will be returned at this time. If you don't want the thread performing the &quot;join&quot; to die as well, you should either wrap the &quot;join&quot; in an &quot;eval&quot; or use the &quot;eval&quot; thread method instead of &quot;join&quot;.</p> </dd> 
<dt>detach</dt> 
<dd>&quot;detach&quot; tells a thread that it is never going to be joined i.e. that all traces of its existence can be removed once it stops running. Errors in detached threads will not be visible anywhere - if you want to catch them, you should use $SIG{__DIE__} or something like that.</dd> 
<dt>equal</dt> 
<dd>&quot;equal&quot; tests whether two thread objects represent the same thread and returns true if they do.</dd> 
<dt>tid</dt> 
<dd>The &quot;tid&quot; method returns the tid of a thread. The tid is a monotonically increasing integer assigned when a thread is created. The main thread of a program will have a tid of zero, while subsequent threads will have tids assigned starting with one.</dd> 
<dt>done</dt> 
<dd>The &quot;done&quot; method returns true if the thread you're checking has finished, and false otherwise.</dd>
</dl> <h2>DEFUNCT</h2>
<p>The following were implemented with <i>5005threads</i>, but are no longer available with <i>ithreads</i>.</p>
<dl> 
<dt>lock(\&amp;sub)</dt> 
<dd>With 5005threads, you could also &quot;lock&quot; a sub such that any calls to that sub from another thread would block until the lock was released. <p>Also, subroutines could be declared with the &quot;:locked&quot; attribute which would serialize access to the subroutine, but allowed different threads non-simultaneous access.</p> </dd> 
<dt>eval</dt> 
<dd>The &quot;eval&quot; method wrapped an &quot;eval&quot; around a &quot;join&quot;, and so waited for a thread to exit, passing along any values the thread might have returned and placing any errors into $@.</dd> 
<dt>flags</dt> 
<dd>The &quot;flags&quot; method returned the flags for the thread - an integer value corresponding to the internal flags for the thread.</dd>
</dl> <h2>SEE ALSO</h2>
<p>threads, threads::shared, Thread::Queue, Thread::Semaphore</p>
