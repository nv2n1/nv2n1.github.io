---
title: "MCE::Child(3)"
name: "mce-child"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-child/"
description: "MCE::Child – A threads-like parallelization module compatible with Perl 5.8"
---

<p>MCE::Child – A threads-like parallelization module compatible with Perl 5.8</p> <h2>VERSION</h2>
<p>This document describes MCE::Child version 1.902</p> <h2>SYNOPSIS</h2>
<pre><code> use MCE::Child;
 MCE::Child-&gt;init(
     max_workers =&gt; 'auto',   # default undef, unlimited
     # Specify a percentage. MCE::Child 1.876+.
     max_workers =&gt; '25%',    # 4 on HW with 16 lcores
     max_workers =&gt; '50%',    # 8 on HW with 16 lcores
     child_timeout =&gt; 20,     # default undef, no timeout
     posix_exit =&gt; 1,         # default undef, CORE::exit
     void_context =&gt; 1,       # default undef
     on_start =&gt; sub {
         my ( $pid, $ident ) = @_;
         ...
     },
     on_finish =&gt; sub {
         my ( $pid, $exit, $ident, $signal, $error, @ret ) = @_;
         ...
     }
 );
 MCE::Child-&gt;create( sub { print "Hello from child\n" } )-&gt;join();
 sub parallel {
     my ($arg1) = @_;
     print "Hello again, $arg1\n" if defined($arg1);
     print "Hello again, $_\n"; # same thing
 }
 MCE::Child-&gt;create( \&amp;parallel, $_ ) for 1 .. 3;
 my @procs    = MCE::Child-&gt;list();
 my @pids     = MCE::Child-&gt;list_pids();
 my @running  = MCE::Child-&gt;list_running();
 my @joinable = MCE::Child-&gt;list_joinable();
 my @count    = MCE::Child-&gt;pending();
 # Joining is orderly, e.g. child1 is joined first, child2, child3.
 $_-&gt;join() for @procs;   # (or)
 $_-&gt;join() for @joinable;
 # Joining occurs immediately as child processes complete execution.
 1 while MCE::Child-&gt;wait_one();
 my $child = mce_child { foreach (@files) { ... } };
 $child-&gt;join();
 if ( my $err = $child-&gt;error() ) {
     warn "Child error: $err\n";
 }
 # Get a child's object
 $child = MCE::Child-&gt;self();
 # Get a child's ID
 $pid = MCE::Child-&gt;pid();  # $$
 $pid = $child-&gt;pid();
 $pid = MCE::Child-&gt;tid();  # tid is an alias for pid
 $pid = $child-&gt;tid();
 # Test child objects
 if ( $child1 == $child2 ) {
     ...
 }
 # Give other workers a chance to run
 MCE::Child-&gt;yield();
 MCE::Child-&gt;yield(0.05);
 # Return context, wantarray aware
 my ($value1, $value2) = $child-&gt;join();
 my $value = $child-&gt;join();
 # Check child's state
 if ( $child-&gt;is_running() ) {
     sleep 1;
 }
 if ( $child-&gt;is_joinable() ) {
     $child-&gt;join();
 }
 # Send a signal to a child
 $child-&gt;kill('SIGUSR1');
 # Exit a child
 MCE::Child-&gt;exit(0);
 MCE::Child-&gt;exit(0, @ret);</code></pre><h2>DESCRIPTION</h2>
<p>MCE::Child is a fork of MCE::Hobo for compatibility with Perl 5.8.</p>
<p>A child is a migratory worker inside the machine that carries the asynchronous gene. Child processes are equipped with &quot;threads&quot;-like capability for running code asynchronously. Unlike threads, each child is a unique process to the underlying OS. The IPC is handled via &quot;MCE::Channel&quot;, which runs on all the major platforms including Cygwin and Strawberry Perl.</p>
<p>&quot;MCE::Child&quot; may be used as a standalone or together with &quot;MCE&quot; including running alongside &quot;threads&quot;.</p>

<pre> use MCE::Child;
 use MCE::Shared;
 # synopsis: head -20 file.txt | perl script.pl
 my $ifh = MCE::Shared-&gt;handle( &quot;&lt;&quot;, \*STDIN  );  # shared
 my $ofh = MCE::Shared-&gt;handle( &quot;&gt;&quot;, \*STDOUT );
 my $ary = MCE::Shared-&gt;array();
 sub parallel_task {
     my ( $id ) = @_;
     while ( &lt;$ifh&gt; ) {
         printf {$ofh} &quot;[ %4d ] %s&quot;, $., $_;
       # $ary-&gt;[ $. - 1 ] = &quot;[ ID $id ] read line $.\n&quot; );  # dereferencing
         $ary-&gt;set( $. - 1, &quot;[ ID $id ] read line $.\n&quot; );  # faster via OO
     }
 }
 my $child1 = MCE::Child-&gt;new( &quot;parallel_task&quot;, 1 );
 my $child2 = MCE::Child-&gt;new( \&amp;parallel_task, 2 );
 my $child3 = MCE::Child-&gt;new( sub { parallel_task(3) } );
 $_-&gt;join for MCE::Child-&gt;list();  # ditto: MCE::Child-&gt;wait_all();
 # search array (total one round-trip via IPC)
 my @vals = $ary-&gt;vals( &quot;val =~ / ID 2 /&quot; );
 print {*STDERR} join(&quot;&quot;, @vals);
</pre> <h2>API DOCUMENTATION</h2>
<dl> 
<dt>$child = MCE::Child-&gt;create( FUNCTION, ARGS )</dt> 
 
<dt>$child = MCE::Child-&gt;new( FUNCTION, ARGS )</dt> 
<dd>This will create a new child process that will begin execution with function as the entry point, and optionally ARGS for list of parameters. It will return the corresponding MCE::Child object, or undef if child creation failed. <p><i>FUNCTION</i> may either be the name of a function, an anonymous subroutine, or a code ref.</p>  <pre> my $child = MCE::Child-&gt;create( &quot;func_name&quot;, ... );
     # or
 my $child = MCE::Child-&gt;create( sub { ... }, ... );
     # or
 my $child = MCE::Child-&gt;create( \&amp;func, ... );
    </pre> </dd> 
<dt>$child = MCE::Child-&gt;create( { options }, FUNCTION, ARGS )</dt> 
 
<dt>$child = MCE::Child-&gt;create( IDENT, FUNCTION, ARGS )</dt> 
<dd>Options, excluding &quot;ident&quot;, may be specified globally via the &quot;init&quot; function. Otherwise, &quot;ident&quot;, &quot;child_timeout&quot;, &quot;posix_exit&quot;, and &quot;void_context&quot; may be set uniquely. <p>The &quot;ident&quot; option is used by callback functions &quot;on_start&quot; and &quot;on_finish&quot; for identifying the started and finished child process respectively.</p>  <pre> my $child1 = MCE::Child-&gt;create( { posix_exit =&gt; 1 }, sub {
     ...
 } );
 $child1-&gt;join;
 my $child2 = MCE::Child-&gt;create( { child_timeout =&gt; 3 }, sub {
     sleep 1 for ( 1 .. 9 );
 } );
 $child2-&gt;join;
 if ( $child2-&gt;error() eq &quot;Child timed out\n&quot; ) {
     ...
 }
    </pre> <p>The new() method is an alias for create().</p> </dd> 
<dt>mce_child { BLOCK } ARGS;</dt> 
 
<dt>mce_child { BLOCK };</dt> 
<dd>&quot;mce_child&quot; runs the block asynchronously similarly to &quot;MCE::Child-&gt;create()&quot;. It returns the child object, or undef if child creation failed.  <pre> my $child = mce_child { foreach (@files) { ... } };
 $child-&gt;join();
 if ( my $err = $child-&gt;error() ) {
     warn(&quot;Child error: $err\n&quot;);
 }
    </pre> </dd> 
<dt>$child-&gt;<b>join()</b></dt> 
<dd>This will wait for the corresponding child process to complete its execution. In non-voided context, join() will return the value(s) of the entry point function. <p>The context (void, scalar or list) for the return value(s) for &quot;join&quot; is determined at the time of joining and mostly &quot;wantarray&quot; aware.</p>  <pre> my $child1 = MCE::Child-&gt;create( sub {
     my @res = qw(foo bar baz);
     return (@res);
 });
 my @res1 = $child1-&gt;join();  # ( foo, bar, baz )
 my $res1 = $child1-&gt;join();  #   baz
 my $child2 = MCE::Child-&gt;create( sub {
     return 'foo';
 });
 my @res2 = $child2-&gt;join();  # ( foo )
 my $res2 = $child2-&gt;join();  #   foo
    </pre> </dd> 
<dt>$child1-&gt;equal( $child2 )</dt> 
<dd>Tests if two child objects are the same child or not. Child comparison is based on process IDs. This is overloaded to the more natural forms.  <pre> if ( $child1 == $child2 ) {
     print(&quot;Child objects are the same\n&quot;);
 }
 # or
 if ( $child1 != $child2 ) {
     print(&quot;Child objects differ\n&quot;);
 }
    </pre> </dd> 
<dt>$child-&gt;<b>error()</b></dt> 
<dd>Child processes are executed in an &quot;eval&quot; context. This method will return &quot;undef&quot; if the child terminates <i>normally</i>. Otherwise, it returns the value of $@ associated with the child's execution status in its &quot;eval&quot; context.</dd> 
<dt>$child-&gt;<b>exit()</b></dt> 
<dd>This sends 'SIGQUIT' to the child process, notifying the child to exit. It returns the child object to allow for method chaining. It is important to join later if not immediately to not leave a zombie or defunct process.  <pre> $child-&gt;exit()-&gt;join();
 ...
 $child-&gt;join();  # later
    </pre> </dd> 
<dt>MCE::Child-&gt;exit( 0 )</dt> 
 
<dt>MCE::Child-&gt;exit( 0, @ret )</dt> 
<dd>A child can exit at any time by calling &quot;MCE::Child-&gt;exit()&quot;. Otherwise, the behavior is the same as exit(status) when called from the main process. The child process may optionally return data, to be sent via IPC.</dd> 
<dt>MCE::Child-&gt;<b>finish()</b></dt> 
<dd>This class method is called automatically by &quot;END&quot;, but may be called explicitly. An error is emitted via croak if there are active child processes not yet joined.  <pre> MCE::Child-&gt;create( 'task1', $_ ) for 1 .. 4;
 $_-&gt;join for MCE::Child-&gt;list();
 MCE::Child-&gt;create( 'task2', $_ ) for 1 .. 4;
 $_-&gt;join for MCE::Child-&gt;list();
 MCE::Child-&gt;create( 'task3', $_ ) for 1 .. 4;
 $_-&gt;join for MCE::Child-&gt;list();
 MCE::Child-&gt;finish();
    </pre> </dd> 
<dt>MCE::Child-&gt;init( options )</dt> 
<dd>The init function accepts a list of MCE::Child options. <p>In scalar context (API available since 1.897), call &quot;MCE::Child-&quot;finish&gt; automatically upon leaving the scope or program.</p>  <pre> my $guard = MCE::Child-&gt;init(
     max_workers =&gt; 'auto',   # default undef, unlimited
     # Specify a percentage. MCE::Child 1.876+.
     max_workers =&gt; '25%',    # 4 on HW with 16 lcores
     max_workers =&gt; '50%',    # 8 on HW with 16 lcores
     child_timeout =&gt; 20,     # default undef, no timeout
     posix_exit =&gt; 1,         # default undef, CORE::exit
     void_context =&gt; 1,       # default undef
     on_start =&gt; sub {
         my ( $pid, $ident ) = @_;
         ...
     },
     on_finish =&gt; sub {
         my ( $pid, $exit, $ident, $signal, $error, @ret ) = @_;
         ...
     }
 );
 # Identification given as an option or the 1st argument.
 for my $key ( 'aa' .. 'zz' ) {
     MCE::Child-&gt;create( { ident =&gt; $key }, sub { ... } );
     MCE::Child-&gt;create( $key, sub { ... } );
 }
 MCE::Child-&gt;wait_all;
    </pre> <p>Set &quot;max_workers&quot; if you want to limit the number of workers by waiting automatically for an available slot. Specify a percentage or &quot;auto&quot; to obtain the number of logical cores via MCE::Util::get_ncpu().</p> <p>Set &quot;child_timeout&quot;, in number of seconds, if you want the child process to terminate after some time. The default is 0 for no timeout.</p> <p>Set &quot;posix_exit&quot; to avoid all END and destructor processing. Constructing MCE::Child inside a thread implies 1 or if present CGI, FCGI, Coro, Curses, Gearman::Util, Gearman::XS, LWP::UserAgent, Mojo::IOLoop, STFL, Tk, Wx, or Win32::GUI.</p> <p>Set &quot;void_context&quot; to create the child process in void context for the return value. Otherwise, the return context is wantarray-aware for join() and result() and determined when retrieving the data.</p> <p>The callback options &quot;on_start&quot; and &quot;on_finish&quot; are called in the parent process after starting the worker and later when terminated. The arguments for the subroutines were inspired by Parallel::ForkManager.</p> <p>The parameters for &quot;on_start&quot; are the following:</p>  <pre> - pid of the child process
 - identification (ident option or 1st arg to create)
    </pre> <p>The parameters for &quot;on_finish&quot; are the following:</p>  <pre> - pid of the child process
 - program exit code
 - identification (ident option or 1st arg to create)
 - exit signal id
 - error message from eval inside MCE::Child
 - returned data
    </pre> </dd> 
<dt>$child-&gt;<b>is_running()</b></dt> 
<dd>Returns true if a child is still running.</dd> 
<dt>$child-&gt;<b>is_joinable()</b></dt> 
<dd>Returns true if the child has finished running and not yet joined.</dd> 
<dt>$child-&gt;kill( 'SIG...' )</dt> 
<dd>Sends the specified signal to the child. Returns the child object to allow for method chaining. As with &quot;exit&quot;, it is important to join eventually if not immediately to not leave a zombie or defunct process.  <pre> $child-&gt;kill('SIG...')-&gt;join();
    </pre> <p>The following is a parallel demonstration comparing &quot;MCE::Shared&quot; against &quot;Redis&quot; and &quot;Redis::Fast&quot; on a Fedora 23 VM. Joining begins after all workers have been notified to quit.</p>  <pre> use Time::HiRes qw(time);
 use Redis;
 use Redis::Fast;
 use MCE::Child;
 use MCE::Shared;
 my $redis = Redis-&gt;new();
 my $rfast = Redis::Fast-&gt;new();
 my $array = MCE::Shared-&gt;array();
 sub parallel_redis {
     my ($_redis) = @_;
     my ($count, $quit, $len) = (0, 0);
     # instead, use a flag to exit loop
     $SIG{'QUIT'} = sub { $quit = 1 };
     while () {
         $len = $_redis-&gt;rpush('list', $count++);
         last if $quit;
     }
     $count;
 }
 sub parallel_array {
     my ($count, $quit, $len) = (0, 0);
     # do not exit from inside handler
     $SIG{'QUIT'} = sub { $quit = 1 };
     while () {
         $len = $array-&gt;push($count++);
         last if $quit;
     }
     $count;
 }
 sub benchmark_this {
     my ($desc, $num_procs, $timeout, $code, @args) = @_;
     my ($start, $total) = (time(), 0);
     MCE::Child-&gt;new($code, @args) for 1..$num_procs;
     sleep $timeout;
     # joining is not immediate; ok
     $_-&gt;kill('QUIT') for MCE::Child-&gt;list();
     # joining later; ok
     $total += $_-&gt;join() for MCE::Child-&gt;list();
     printf &quot;$desc &lt;&gt; duration: %0.03f secs, count: $total\n&quot;,
         time() - $start;
     sleep 0.2;
 }
 benchmark_this('Redis      ', 8, 5.0, \&amp;parallel_redis, $redis);
 benchmark_this('Redis::Fast', 8, 5.0, \&amp;parallel_redis, $rfast);
 benchmark_this('MCE::Shared', 8, 5.0, \&amp;parallel_array);
    </pre> </dd> 
<dt>MCE::Child-&gt;<b>list()</b></dt> 
<dd>Returns a list of all child objects not yet joined.  <pre> @procs = MCE::Child-&gt;list();
    </pre> </dd> 
<dt>MCE::Child-&gt;<b>list_pids()</b></dt> 
<dd>Returns a list of all child pids not yet joined (available since 1.849).  <pre> @pids = MCE::Child-&gt;list_pids();
 $SIG{INT} = $SIG{HUP} = $SIG{TERM} = sub {
     # Signal workers all at once
     CORE::kill('KILL', MCE::Child-&gt;list_pids());
     exec('reset');
 };
    </pre> </dd> 
<dt>MCE::Child-&gt;<b>list_running()</b></dt> 
<dd>Returns a list of all child objects that are still running.  <pre> @procs = MCE::Child-&gt;list_running();
    </pre> </dd> 
<dt>MCE::Child-&gt;<b>list_joinable()</b></dt> 
<dd>Returns a list of all child objects that have completed running. Thus, ready to be joined without blocking.  <pre> @procs = MCE::Child-&gt;list_joinable();
    </pre> </dd> 
<dt>MCE::Child-&gt;max_workers([ N ])</dt> 
<dd>Getter and setter for max_workers. Specify a number or 'auto' to acquire the total number of cores via MCE::Util::get_ncpu. Specify a false value to set back to no limit.</dd> 
<dt>MCE::Child-&gt;<b>pending()</b></dt> 
<dd>Returns a count of all child objects not yet joined.  <pre> $count = MCE::Child-&gt;pending();
    </pre> </dd> 
<dt>$child-&gt;<b>result()</b></dt> 
<dd>Returns the result obtained by &quot;join&quot;, &quot;wait_one&quot;, or &quot;wait_all&quot;. If the process has not yet exited, waits for the corresponding child to complete its execution.  <pre> use MCE::Child;
 use Time::HiRes qw(sleep);
 sub task {
     my ($id) = @_;
     sleep $id * 0.333;
     return $id;
 }
 MCE::Child-&gt;create('task', $_) for ( reverse 1 .. 3 );
 # 1 while MCE::Child-&gt;wait_one();
 while ( my $child = MCE::Child-&gt;wait_one() ) {
     my $err = $child-&gt;error() || 'no error';
     my $res = $child-&gt;result();
     my $pid = $child-&gt;pid();
     print &quot;[$pid] $err : $res\n&quot;;
 }
    </pre> <p>Like &quot;join&quot; described above, the context (void, scalar or list) for the return value(s) is determined at the time &quot;result&quot; is called and mostly &quot;wantarray&quot; aware.</p>  <pre> my $child1 = MCE::Child-&gt;create( sub {
     my @res = qw(foo bar baz);
     return (@res);
 });
 my @res1 = $child1-&gt;result();  # ( foo, bar, baz )
 my $res1 = $child1-&gt;result();  #   baz
 my $child2 = MCE::Child-&gt;create( sub {
     return 'foo';
 });
 my @res2 = $child2-&gt;result();  # ( foo )
 my $res2 = $child2-&gt;result();  #   foo
    </pre> </dd> 
<dt>MCE::Child-&gt;<b>seed()</b></dt> 
<dd>Class method that returns the internal random generated seed or undefined. The seed is generated once during init or initial create. <p>Current API available since 1.895.</p> </dd> 
<dt>MCE::Child-&gt;<b>self()</b></dt> 
<dd>Class method that allows a child to obtain it's own <i>MCE::Child</i> object.</dd> 
<dt>$child-&gt;<b>pid()</b></dt> 
 
<dt>$child-&gt;<b>tid()</b></dt> 
<dd>Returns the ID of the child.  <pre> pid: $$  process id
 tid: $$  alias for pid
    </pre> </dd> 
<dt>MCE::Child-&gt;<b>pid()</b></dt> 
 
<dt>MCE::Child-&gt;<b>tid()</b></dt> 
<dd>Class methods that allows a child to obtain its own ID.  <pre> pid: $$  process id
 tid: $$  alias for pid
    </pre> </dd> 
<dt>MCE::Child-&gt;<b>wait_one()</b></dt> 
 
<dt>MCE::Child-&gt;<b>waitone()</b></dt> 
 
<dt>MCE::Child-&gt;<b>wait_all()</b></dt> 
 
<dt>MCE::Child-&gt;<b>waitall()</b></dt> 
<dd>Meaningful for the manager process only, waits for one or all child processes to complete execution. Afterwards, returns the corresponding child objects. If a child doesn't exist, returns the &quot;undef&quot; value or an empty list for &quot;wait_one&quot; and &quot;wait_all&quot; respectively. <p>The &quot;waitone&quot; and &quot;waitall&quot; methods are aliases for compatibility with &quot;MCE::Hobo&quot;.</p>  <pre> use MCE::Child;
 use Time::HiRes qw(sleep);
 sub task {
     my $id = shift;
     sleep $id * 0.333;
     return $id;
 }
 MCE::Child-&gt;create('task', $_) for ( reverse 1 .. 3 );
 # join, traditional use case
 $_-&gt;join() for MCE::Child-&gt;list();
 # wait_one, simplistic use case
 1 while MCE::Child-&gt;wait_one();
 # wait_one
 while ( my $child = MCE::Child-&gt;wait_one() ) {
     my $err = $child-&gt;error() || 'no error';
     my $res = $child-&gt;result();
     my $pid = $child-&gt;pid();
     print &quot;[$pid] $err : $res\n&quot;;
 }
 # wait_all
 my @procs = MCE::Child-&gt;wait_all();
 for ( @procs ) {
     my $err = $_-&gt;error() || 'no error';
     my $res = $_-&gt;result();
     my $pid = $_-&gt;pid();
     print &quot;[$pid] $err : $res\n&quot;;
 }
    </pre> </dd> 
<dt>MCE::Child-&gt;yield( [ floating_seconds ] )</dt> 
<dd>Give other workers a chance to run, optionally for given time. Yield behaves similarly to MCE's interval option. It throttles workers from running too fast. A demonstration is provided in the next section for fetching URLs in parallel. <p>The default &quot;floating_seconds&quot; is 0.008 and 0.015 on UNIX and Windows, respectively. Pass 0 if simply wanting to give other workers a chance to run.</p>  <pre> # total run time: 1.00 second
 MCE::Child-&gt;create( sub { MCE::Child-&gt;yield(0.25) } ) for 1 .. 4;
 MCE::Child-&gt;wait_all();
    </pre> </dd>
</dl> <h2>THREADS-like DETACH CAPABILITY</h2>
<p>Threads-like detach capability was added starting with the 1.867 release.</p>
<p>A threads example is shown first followed by the MCE::Child example. All one needs to do is set the CHLD signal handler to IGNORE. Unfortunately, this works on UNIX platforms only. The child process restores the CHLD handler to default, so is able to deeply spin workers and reap if desired.</p>

<pre> use threads;
 for ( 1 .. 8 ) {
     async {
         # do something
     }-&gt;detach;
 }
 use MCE::Child;
 # Have the OS reap workers automatically when exiting.
 # The on_finish option is ignored if specified (no-op).
 # Ensure not inside a thread on UNIX platforms.
 $SIG{CHLD} = 'IGNORE';
 for ( 1 .. 8 ) {
     mce_child {
         # do something
     };
 }
 # Optionally, wait for any remaining workers before leaving.
 # This is necessary if workers are consuming shared objects,
 # constructed via MCE::Shared.
 MCE::Child-&gt;wait_all;
</pre>
<p>The following is another way and works on Windows. Here, the on_finish handler works as usual.</p>

<pre> use MCE::Child;
 MCE::Child-&gt;init(
     on_finish = sub {
         ...
     },
 );
 for ( 1 .. 8 ) {
     $_-&gt;join for MCE::Child-&gt;list_joinable;
     mce_child {
         # do something
     };
 }
 MCE::Child-&gt;wait_all;
</pre> <h2>PARALLEL::FORKMANAGER-like DEMONSTRATION</h2>
<p>MCE::Child behaves similarly to threads for the most part. It also provides Parallel::ForkManager-like capabilities. The &quot;Parallel::ForkManager&quot; example is shown first followed by a version using &quot;MCE::Child&quot;.</p>
<dl> 
<dt>Parallel::ForkManager</dt> 
<dd> <pre> use strict;
 use warnings;
 use Parallel::ForkManager;
 use Time::HiRes 'time';
 my $start = time;
 my $pm = Parallel::ForkManager-&gt;new(10);
 $pm-&gt;set_waitpid_blocking_sleep(0);
 $pm-&gt;run_on_finish( sub {
     my ($pid, $exit_code, $ident, $exit_signal, $core_dumped, $resp) = @_;
     print &quot;child $pid completed: $ident =&gt; &quot;, $resp-&gt;[0], &quot;\n&quot;;
 });
 DATA_LOOP:
 foreach my $data ( 1..2000 ) {
     # forks and returns the pid for the child
     my $pid = $pm-&gt;start($data) and next DATA_LOOP;
     my $ret = [ $data * 2 ];
     $pm-&gt;finish(0, $ret);
 }
 $pm-&gt;wait_all_children;
 printf STDERR &quot;duration: %0.03f seconds\n&quot;, time - $start;
    </pre> </dd> 
<dt>MCE::Child</dt> 
<dd> <pre> use strict;
 use warnings;
 use MCE::Child 1.843;
 use Time::HiRes 'time';
 my $start = time;
 MCE::Child-&gt;init(
     max_workers =&gt; 10,
     on_finish   =&gt; sub {
         my ($pid, $exit_code, $ident, $exit_signal, $error, $resp) = @_;
         print &quot;child $pid completed: $ident =&gt; &quot;, $resp-&gt;[0], &quot;\n&quot;;
     }
 );
 foreach my $data ( 1..2000 ) {
     MCE::Child-&gt;create( $data, sub {
         [ $data * 2 ];
     });
 }
 MCE::Child-&gt;wait_all;
 printf STDERR &quot;duration: %0.03f seconds\n&quot;, time - $start;
    </pre> </dd> 
<dt>Time to spin 2,000 workers and obtain results (in seconds).</dt> 
<dd>Results were obtained on a Macbook Pro (2.6 GHz ~ 3.6 GHz with Turbo Boost). Parallel::ForkManager 2.02 uses Moo. Therefore, I ran again with Moo loaded at the top of the script.  <pre> MCE::Hobo uses MCE::Shared to retrieve data during reaping.
 MCE::Child uses MCE::Channel, no shared-manager.
          Version  Cygwin   Windows  Linux   macOS  FreeBSD
 MCE::Child 1.843  19.099s  17.091s  0.965s  1.534s  1.229s
  MCE::Hobo 1.843  20.514s  19.594s  1.246s  1.629s  1.613s
      P::FM 1.20   19.703s  19.235s  0.875s  1.445s  1.346s
 MCE::Child 1.843  20.426s  18.417s  1.116s  1.632s  1.338s  Moo loaded
  MCE::Hobo 1.843  21.809s  20.810s  1.407s  1.759s  1.722s  Moo loaded
      P::FM 2.02   21.668s  25.927s  1.882s  2.612s  2.483s  Moo used
    </pre> </dd> 
<dt>Set posix_exit to avoid all END and destructor processing.</dt> 
<dd>This is helpful for reducing overhead when workers exit. Ditto if using a Perl module not parallel safe. The option is ignored on Windows &quot;$^O eq 'MSWin32'&quot;.  <pre> MCE::Child-&gt;init( posix_exit =&gt; 1, ... );
  MCE::Hobo-&gt;init( posix_exit =&gt; 1, ... );
          Version  Cygwin   Windows  Linux   macOS  FreeBSD
 MCE::Child 1.843  19.815s  ignored  0.824s  1.284s  1.245s  Moo loaded
  MCE::Hobo 1.843  21.029s  ignored  0.953s  1.335s  1.439s  Moo loaded
    </pre> </dd>
</dl> <h2>PARALLEL HTTP GET DEMONSTRATION USING ANYEVENT</h2>
<p>This demonstration constructs two queues, two handles, starts the shared-manager process if needed, and spawns four workers. For this demonstration, am chunking 64 URLs per job. In reality, one may run with 200 workers and chunk 300 URLs on a 24-way box.</p>

<pre> # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
 # perl demo.pl              -- all output
 # perl demo.pl  &gt;/dev/null  -- mngr/child output
 # perl demo.pl 2&gt;/dev/null  -- show results only
 #
 # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
 use strict;
 use warnings;
 use AnyEvent;
 use AnyEvent::HTTP;
 use Time::HiRes qw( time );
 use MCE::Child;
 use MCE::Shared;
 # Construct two queues, input and return.
 my $que = MCE::Shared-&gt;queue();
 my $ret = MCE::Shared-&gt;queue();
 # Construct shared handles for serializing output from many workers
 # writing simultaneously. This prevents garbled output.
 mce_open my $OUT, &quot;&gt;&gt;&quot;, \*STDOUT or die &quot;open error: $!&quot;;
 mce_open my $ERR, &quot;&gt;&gt;&quot;, \*STDERR or die &quot;open error: $!&quot;;
 # Spawn workers early for minimum memory consumption.
 MCE::Child-&gt;create({ posix_exit =&gt; 1 }, 'task', $_) for 1 .. 4;
 # Obtain or generate input data for workers to process.
 my ( $count, @urls ) = ( 0 );
 push @urls, map { &quot;http://127.0.0.$_/&quot;   } 1..254;
 push @urls, map { &quot;http://192.168.0.$_/&quot; } 1..254; # 508 URLs total
 while ( @urls ) {
     my @chunk = splice(@urls, 0, 64);
     $que-&gt;enqueue( { ID =&gt; ++$count, INPUT =&gt; \@chunk } );
 }
 # So that workers leave the loop after consuming the queue.
 $que-&gt;end();
 # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
 # Loop for the manager process. The manager may do other work if
 # need be and periodically check $ret-&gt;pending() not shown here.
 #
 # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
 my $start = time;
 printf {$ERR} &quot;Mngr  - entering loop\n&quot;;
 while ( $count ) {
     my ( $result, $failed ) = $ret-&gt;dequeue( 2 );
     # Remove ID from result, so not treated as a URL item.
     printf {$ERR} &quot;Mngr  - received job %s\n&quot;, delete $result-&gt;{ID};
     # Display the URL and the size captured.
     foreach my $url ( keys %{ $result } ) {
         printf {$OUT} &quot;%s: %d\n&quot;, $url, length($result-&gt;{$url})
             if $result-&gt;{$url};  # url has content
     }
     # Display URLs could not reach.
     if ( @{ $failed } ) {
         foreach my $url ( @{ $failed } ) {
             print {$OUT} &quot;Failed: $url\n&quot;;
         }
     }
     # Decrement the count.
     $count--;
 }
 MCE::Child-&gt;wait_all();
 printf {$ERR} &quot;Mngr  - exiting loop\n\n&quot;;
 printf {$ERR} &quot;Duration: %0.3f seconds\n\n&quot;, time - $start;
 exit;
 # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
 # Child processes enqueue two items ( $result and $failed ) per each
 # job for the manager process. Likewise, the manager process dequeues
 # two items above. Optionally, child processes may include the ID in
 # the result.
 #
 # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
 sub task {
     my ( $id ) = @_;
     printf {$ERR} &quot;Child $id entering loop\n&quot;;
     while ( my $job = $que-&gt;dequeue() ) {
         my ( $result, $failed ) = ( { ID =&gt; $job-&gt;{ID} }, [ ] );
         # Walk URLs, provide a hash and array refs for data.
         printf {$ERR} &quot;Child $id running  job $job-&gt;{ID}\n&quot;;
         walk( $job, $result, $failed );
         # Send results to the manager process.
         $ret-&gt;enqueue( $result, $failed );
     }
     printf {$ERR} &quot;Child $id exiting loop\n&quot;;
 }
 sub walk {
     my ( $job, $result, $failed ) = @_;
     # Yielding is critical when running an event loop in parallel.
     # Not doing so means that the app may reach contention points
     # with the firewall and likely impose unnecessary hardship at
     # the OS level. The idea here is not to have multiple workers
     # initiate HTTP requests to a batch of URLs at the same time.
     # Yielding behaves similarly like scatter to have the child
     # process run solo for a fraction of time.
     MCE::Child-&gt;yield( 0.03 );
     my $cv = AnyEvent-&gt;condvar();
     # Populate the hash ref for the URLs it could reach.
     # Do not mix AnyEvent timeout with child timeout.
     # Therefore, choose event timeout when available.
     foreach my $url ( @{ $job-&gt;{INPUT} } ) {
         $cv-&gt;begin();
         http_get $url, timeout =&gt; 2, sub {
             my ( $data, $headers ) = @_;
             $result-&gt;{$url} = $data;
             $cv-&gt;end();
         };
     }
     $cv-&gt;recv();
     # Populate the array ref for URLs it could not reach.
     foreach my $url ( @{ $job-&gt;{INPUT} } ) {
         push @{ $failed }, $url unless (exists $result-&gt;{ $url });
     }
     return;
 }
 __END__
 $ perl demo.pl
 Child 1 entering loop
 Child 2 entering loop
 Child 3 entering loop
 Mngr  - entering loop
 Child 2 running  job 2
 Child 3 running  job 3
 Child 1 running  job 1
 Child 4 entering loop
 Child 4 running  job 4
 Child 2 running  job 5
 Mngr  - received job 2
 Child 3 running  job 6
 Mngr  - received job 3
 Child 1 running  job 7
 Mngr  - received job 1
 Child 4 running  job 8
 Mngr  - received job 4
 http://192.168.0.1/: 3729
 Child 2 exiting loop
 Mngr  - received job 5
 Child 3 exiting loop
 Mngr  - received job 6
 Child 1 exiting loop
 Mngr  - received job 7
 Child 4 exiting loop
 Mngr  - received job 8
 Mngr  - exiting loop
 Duration: 4.131 seconds
</pre> <h2>CROSS-PLATFORM TEMPLATE FOR BINARY EXECUTABLE</h2>
<p>Making an executable is possible with the PAR::Packer module. On the Windows platform, threads, threads::shared, and exiting via threads are necessary for the binary to exit successfully.</p>

<pre> # https://metacpan.org/pod/PAR::Packer
 # https://metacpan.org/pod/pp
 #
 #   pp -o demo.exe demo.pl
 #   ./demo.exe
 use strict;
 use warnings;
 use if $^O eq &quot;MSWin32&quot;, &quot;threads&quot;;
 use if $^O eq &quot;MSWin32&quot;, &quot;threads::shared&quot;;
 # Include minimum dependencies for MCE::Child.
 # Add other modules required by your application here.
 use Storable ();
 use Time::HiRes ();
 # use IO::FDPass ();  # optional: for condvar, handle, queue
 # use Sereal ();      # optional: for faster serialization
 use MCE::Child;
 use MCE::Shared;
 # For PAR to work on the Windows platform, one must include manually
 # any shared modules used by the application.
 # use MCE::Shared::Array;    # if using MCE::Shared-&gt;array
 # use MCE::Shared::Cache;    # if using MCE::Shared-&gt;cache
 # use MCE::Shared::Condvar;  # if using MCE::Shared-&gt;condvar
 # use MCE::Shared::Handle;   # if using MCE::Shared-&gt;handle, mce_open
 # use MCE::Shared::Hash;     # if using MCE::Shared-&gt;hash
 # use MCE::Shared::Minidb;   # if using MCE::Shared-&gt;minidb
 # use MCE::Shared::Ordhash;  # if using MCE::Shared-&gt;ordhash
 # use MCE::Shared::Queue;    # if using MCE::Shared-&gt;queue
 # use MCE::Shared::Scalar;   # if using MCE::Shared-&gt;scalar
 # Et cetera. Only load modules needed for your application.
 use MCE::Shared::Sequence;   # if using MCE::Shared-&gt;sequence
 my $seq = MCE::Shared-&gt;sequence( 1, 9 );
 sub task {
     my ( $id ) = @_;
     while ( defined ( my $num = $seq-&gt;next() ) ) {
         print &quot;$id: $num\n&quot;;
         sleep 1;
     }
 }
 sub main {
     MCE::Child-&gt;new( \&amp;task, $_ ) for 1 .. 3;
     MCE::Child-&gt;wait_all();
 }
 # Main must run inside a thread on the Windows platform or workers
 # will fail duing exiting, causing the exe to crash. The reason is
 # that PAR or a dependency isn't multi-process safe.
 ( $^O eq &quot;MSWin32&quot; ) ? threads-&gt;create(\&amp;main)-&gt;join() : main();
 threads-&gt;exit(0) if $INC{&quot;threads.pm&quot;};
</pre> <h2>LIMITATION</h2>
<p>MCE::Child emits an error when &quot;is_joinable&quot;, &quot;is_running&quot;, and &quot;join&quot; isn't called by the managed process, where the child was spawned. This is a limitation in MCE::Child only due to not involving a shared-manager process for IPC.</p>
<p>This use-case is not typical.</p> <h2>CREDITS</h2>
<p>The inspiration for &quot;MCE::Child&quot; comes from wanting &quot;threads&quot;-like behavior for processes compatible with Perl 5.8. Both can run side-by-side including safe-use by MCE workers. Likewise, the documentation resembles &quot;threads&quot;.</p>
<p>The inspiration for &quot;wait_all&quot; and &quot;wait_one&quot; comes from the &quot;Parallel::WorkUnit&quot; module.</p> <h2>SEE ALSO</h2>
<ul> <li>forks</li> <li>forks::BerkeleyDB</li> <li>MCE::Hobo</li> <li>Parallel::ForkManager</li> <li>Parallel::Loops</li> <li>Parallel::Prefork</li> <li>Parallel::WorkUnit</li> <li>Proc::Fork</li> <li>Thread::Tie</li> <li>threads</li>
</ul> <h2>INDEX</h2>
<p>MCE, MCE::Channel, MCE::Shared</p> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>
