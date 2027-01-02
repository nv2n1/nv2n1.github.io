---
title: "MCE(3)"
name: "mce"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce/"
description: "MCE – Many-Core Engine for Perl providing parallel processing capabilities"
---

<p>MCE – Many-Core Engine for Perl providing parallel processing capabilities</p> <h2>VERSION</h2>
<p>This document describes MCE version 1.902</p>
<p>Many-Core Engine (MCE) for Perl helps enable a new level of performance by maximizing all available cores.</p> <h2>DESCRIPTION</h2>
<p>MCE spawns a pool of workers and therefore does not fork a new process per each element of data. Instead, MCE follows a bank queuing model. Imagine the line being the data and bank-tellers the parallel workers. MCE enhances that model by adding the ability to chunk the next n elements from the input stream to the next available worker.</p> <h2>SYNOPSIS</h2>
<p>This is a simplistic use case of MCE running with 5 workers.</p><pre><code> # Construction using the Core API
 use MCE;
 my $mce = MCE-&gt;new(
    max_workers =&gt; 5,
    user_func =&gt; sub {
       my ($mce) = @_;
       $mce-&gt;say("Hello from " . $mce-&gt;wid);
    }
 );
 $mce-&gt;run;
 # Construction using a MCE model
 use MCE::Flow max_workers =&gt; 5;
 mce_flow sub {
    my ($mce) = @_;
    MCE-&gt;say("Hello from " . MCE-&gt;wid);
 };</code></pre><p>The following is a demonstration for parsing a huge log file in parallel.</p><pre><code> use MCE::Loop;
 MCE::Loop-&gt;init( max_workers =&gt; 8, use_slurpio =&gt; 1 );
 my $pattern  = 'something';
 my $hugefile = 'very_huge.file';
 my @result = mce_loop_f {
    my ($mce, $slurp_ref, $chunk_id) = @_;
    # Quickly determine if a match is found.
    # Process the slurped chunk only if true.
    if ($$slurp_ref =~ /$pattern/m) {
       my @matches;
       # The following is fast on Unix, but performance degrades
       # drastically on Windows beyond 4 workers.
       open my $MEM_FH, '&lt;', $slurp_ref;
       binmode $MEM_FH, ':raw';
       while (&lt;$MEM_FH&gt;) { push @matches, $_ if (/$pattern/); }
       close   $MEM_FH;
       # Therefore, use the following construction on Windows.
       while ( $$slurp_ref =~ /([^\n]+\n)/mg ) {
          my $line = $1; # save $1 to not lose the value
          push @matches, $line if ($line =~ /$pattern/);
       }
       # Gather matched lines.
       MCE-&gt;gather(@matches);
    }
 } $hugefile;
 print join('', @result);</code></pre><p>The next demonstration loops through a sequence of numbers with MCE::Flow.</p><pre><code> use MCE::Flow;
 my $N = shift || 4_000_000;
 sub compute_pi {
    my ( $beg_seq, $end_seq ) = @_;
    my ( $pi, $t ) = ( 0.0 );
    foreach my $i ( $beg_seq .. $end_seq ) {
       $t = ( $i + 0.5 ) / $N;
       $pi += 4.0 / ( 1.0 + $t * $t );
    }
    MCE-&gt;gather( $pi );
 }
 # Compute bounds only, workers receive [ begin, end ] values
 MCE::Flow-&gt;init(
    chunk_size  =&gt; 200_000,
    max_workers =&gt; 8,
    bounds_only =&gt; 1
 );
 my @ret = mce_flow_s sub {
    compute_pi( $_-&gt;[0], $_-&gt;[1] );
 }, 0, $N - 1;
 my $pi = 0.0;  $pi += $_ for @ret;
 printf "pi = %0.13f\n", $pi / $N;  # 3.1415926535898</code></pre><h2>CORE MODULES</h2>
<p>Four modules make up the core engine for MCE.</p>
<dl> 
<dt>MCE::Core</dt> 
<dd>This is the POD documentation describing the core Many-Core Engine (MCE) API. Go here for help with the various MCE options. See also, MCE::Examples for additional demonstrations.</dd> 
<dt>MCE::Mutex</dt> 
<dd>Provides a simple semaphore implementation supporting threads and processes. Two implementations are provided; one via pipes or socket depending on the platform and the other using Fcntl.</dd> 
<dt>MCE::Signal</dt> 
<dd>Provides signal handling, temporary directory creation, and cleanup for MCE.</dd> 
<dt>MCE::Util</dt> 
<dd>Provides utility functions for MCE.</dd>
</dl> <h2>MCE EXTRAS</h2>
<p>There are 5 add-on modules for use with MCE.</p>
<dl> 
<dt>MCE::Candy</dt> 
<dd>Provides a collection of sugar methods and output iterators for preserving output order.</dd> 
<dt>MCE::Channel</dt> 
<dd>Introduced in MCE 1.839, provides queue-like and two-way communication capability. Three implementations &quot;Simple&quot;, &quot;Mutex&quot;, and &quot;Threads&quot; are provided. &quot;Simple&quot; does not involve locking whereas &quot;Mutex&quot; and &quot;Threads&quot; do locking transparently using &quot;MCE::Mutex&quot; and &quot;threads&quot; respectively.</dd> 
<dt>MCE::Child</dt> 
<dd>Also introduced in MCE 1.839, provides a threads-like parallelization module that is compatible with Perl 5.8. It is a fork of MCE::Hobo. The difference is using a common &quot;MCE::Channel&quot; object when yielding and joining.</dd> 
<dt>MCE::Queue</dt> 
<dd>Provides a hybrid queuing implementation for MCE supporting normal queues and priority queues from a single module. MCE::Queue exchanges data via the core engine to enable queuing to work for both children (spawned from fork) and threads.</dd> 
<dt>MCE::Relay</dt> 
<dd>Provides workers the ability to receive and pass information orderly with zero involvement by the manager process. This module is loaded automatically by MCE when specifying the &quot;init_relay&quot; MCE option.</dd>
</dl> <h2>MCE MODELS</h2>
<p>The MCE models are sugar syntax on top of the MCE::Core API. Two MCE options (chunk_size and max_workers) are configured automatically. Moreover, spawning workers and later shutdown occur transparently behind the scene.</p>
<p>Choosing a MCE Model largely depends on the application. It all boils down to how much automation you need MCE to handle transparently. Or if you prefer, constructing the MCE object and running using the core MCE API is fine too.</p>
<dl> 
<dt>MCE::Grep</dt> 
<dd>Provides a parallel grep implementation similar to the native grep function.</dd> 
<dt>MCE::Map</dt> 
<dd>Provides a parallel map implementation similar to the native map function.</dd> 
<dt>MCE::Loop</dt> 
<dd>Provides a parallel for loop implementation.</dd> 
<dt>MCE::Flow</dt> 
<dd>Like &quot;MCE::Loop&quot;, but with support for multiple pools of workers. The pool of workers are configured transparently via the MCE &quot;user_tasks&quot; option.</dd> 
<dt>MCE::Step</dt> 
<dd>Like &quot;MCE::Flow&quot;, but adds a &quot;MCE::Queue&quot; object between each pool of workers. This model, introduced in 1.506, allows one to pass data forward (left to right) from one sub-task into another with little effort.</dd> 
<dt>MCE::Stream</dt> 
<dd>This provides an efficient parallel implementation for chaining multiple maps and greps transparently. Like &quot;MCE::Flow&quot; and &quot;MCE::Step&quot;, it too supports multiple pools of workers. The distinction is that &quot;MCE::Stream&quot; passes data from right to left and done for you transparently.</dd>
</dl> <h2>MISCELLANEOUS</h2>
<p>Miscellaneous additions included with the distribution.</p>
<dl> 
<dt>MCE::Examples</dt> 
<dd>Describes various demonstrations for MCE including a Monte Carlo simulation.</dd> 
<dt>MCE::Subs</dt> 
<dd>Exports functions mapped directly to MCE methods; e.g. mce_wid. The module allows 3 options; :manager, :worker, and :getter.</dd>
</dl> <h2>REQUIREMENTS</h2>
<p>Perl 5.8.0 or later.</p> <h2>SOURCE AND FURTHER READING</h2>
<p>The source and examples are hosted at GitHub.</p>
<ul> <li>&lt;https://github.com/marioroy/mce-perl&gt;</li> <li>&lt;https://github.com/marioroy/mce-examples&gt;</li>
</ul> <h2>SEE ALSO</h2>
<p>Refer to the MCE::Core documentation where the API is described.</p>
<p>&quot;MCE::Shared&quot; provides data sharing capabilities for &quot;MCE&quot;. It includes &quot;MCE::Hobo&quot; for running code asynchronously with the IPC handled by the shared-manager process.</p>
<ul> <li>MCE::Shared</li> <li>MCE::Hobo</li>
</ul> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012-2024 by Mario E. Roy</p>
<p>MCE is released under the same license as Perl.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt; for more information.</p>
