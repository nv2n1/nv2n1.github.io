---
title: "MCE::Mutex(3)"
name: "mce-mutex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-mutex/"
description: "MCE::Mutex – Locking for Many-Core Engine"
---

<p>MCE::Mutex – Locking for Many-Core Engine</p> <h2>VERSION</h2>
<p>This document describes MCE::Mutex version 1.902</p> <h2>SYNOPSIS</h2>
<pre><code> use MCE::Mutex;
 my $mutex = MCE::Mutex-&gt;new;
 {
     use MCE::Flow max_workers =&gt; 4;
     mce_flow sub {
         $mutex-&gt;lock;
         # access shared resource
         my $wid = MCE-&gt;wid; MCE-&gt;say($wid); sleep 1;
         $mutex-&gt;unlock;
     };
 }
 {
     use MCE::Hobo;
     MCE::Hobo-&gt;create('work', $_) for 1..4;
     MCE::Hobo-&gt;waitall;
 }
 {
     use threads;
     threads-&gt;create('work', $_)   for 5..8;
     $_-&gt;join for ( threads-&gt;list );
 }
 sub work {
     my ($id) = @_;
     $mutex-&gt;lock;
     # access shared resource
     print $id, "\n";
     sleep 1;
     $mutex-&gt;unlock;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements locking methods that can be used to coordinate access to shared data from multiple workers spawned as processes or threads.</p>
<p>The inspiration for this module came from reading Mutex for Ruby.</p> <h2>API DOCUMENTATION</h2> <h3>MCE::Mutex-&gt;new ( )</h3> <h3>MCE::Mutex-&gt;new ( impl =&gt; &quot;Channel&quot; )</h3> <h3>MCE::Mutex-&gt;new ( impl =&gt; &quot;Flock&quot;, [ path =&gt; &quot;/tmp/file.lock&quot; ] )</h3> <h3>MCE::Mutex-&gt;new ( path =&gt; &quot;/tmp/file.lock&quot; )</h3>
<p>Creates a new mutex.</p>
<p>Channel locking (the default), unless &quot;path&quot; is given, is through a pipe or socket depending on the platform. The advantage of channel locking is not having to re-establish handles inside new processes and threads.</p>
<p>For Fcntl-based locking, it is the responsibility of the caller to remove the &quot;tempfile&quot;, associated with the mutex, when path is given. Otherwise, it establishes a &quot;tempfile&quot; internally including removal on scope exit.</p> <h3>$mutex-&gt;impl ( void )</h3>
<p>Returns the implementation used for the mutex.</p>

<pre> $m1 = MCE::Mutex-&gt;new( );
 $m1-&gt;impl();   # Channel
 $m2 = MCE::Mutex-&gt;new( path =&gt; /tmp/my.lock );
 $m2-&gt;impl();   # Flock
 $m3 = MCE::Mutex-&gt;new( impl =&gt; &quot;Channel&quot; );
 $m3-&gt;impl();   # Channel
 $m4 = MCE::Mutex-&gt;new( impl =&gt; &quot;Flock&quot; );
 $m4-&gt;impl();   # Flock
</pre>
<p>Current API available since 1.822.</p> <h3>$mutex-&gt;lock ( void )</h3> <h3>$mutex-&gt;lock_exclusive ( void )</h3>
<p>Attempts to grab an exclusive lock and waits if not available. Multiple calls to mutex-&gt;lock by the same process or thread is safe. The mutex will remain locked until mutex-&gt;unlock is called.</p>
<p>The method &quot;lock_exclusive&quot; is an alias for &quot;lock&quot;, available since 1.822.</p>

<pre> ( my $mutex = MCE::Mutex-&gt;new( path =&gt; $0 ) )-&gt;lock_exclusive;
</pre> <h3>$mutex-&gt;lock_shared ( void )</h3>
<p>Like &quot;lock_exclusive&quot;, but attempts to grab a shared lock instead. The &quot;lock_shared&quot; method is an alias to &quot;lock&quot; otherwise for non-Fcntl implementations.</p>
<p>Current API available since 1.822.</p> <h3>$guard = $mutex-&gt;guard_lock ( void )</h3>
<p>This method calls &quot;lock&quot; and returns a guard object. When the guard object is destroyed, it automatically calls &quot;unlock&quot;.</p>
<p>Current API available since 1.889.</p> <h3>$mutex-&gt;unlock ( void )</h3>
<p>Releases the lock. A held lock by an exiting process or thread is released automatically.</p> <h3>$mutex-&gt;synchronize ( sub { ... }, @_ )</h3> <h3>$mutex-&gt;enter ( sub { ... }, @_ )</h3>
<p>Obtains a lock, runs the code block, and releases the lock after the block completes. Optionally, the method is &quot;wantarray&quot; aware.</p>

<pre> my $val = $mutex-&gt;synchronize( sub {
     # access shared resource
     return 'scalar';
 });
 my @ret = $mutex-&gt;enter( sub {
     # access shared resource
     return @list;
 });
</pre>
<p>The method &quot;enter&quot; is an alias for &quot;synchronize&quot;, available since 1.822.</p> <h3>$mutex-&gt;timedwait ( floating_seconds )</h3>
<p>Blocks until obtaining an exclusive lock. A false value is returned if the timeout is reached, and a true value otherwise. The default is 1 second.</p>

<pre> my $mutex = MCE::Mutex-&gt;new( path =&gt; $0 );
 # terminate script if a previous instance is still running
 exit unless $mutex-&gt;timedwait( 2 );
 ...
</pre>
<p>Current API available since 1.822.</p> <h2>INDEX</h2>
<p>MCE, MCE::Core</p> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>
