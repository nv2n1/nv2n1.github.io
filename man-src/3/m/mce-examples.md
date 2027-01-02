---
title: "MCE::Examples(3)"
name: "mce-examples"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-examples/"
description: "MCE::Examples – Various examples and demonstrations"
---

<p>MCE::Examples – Various examples and demonstrations</p> <h2>VERSION</h2>
<p>This document describes MCE::Examples version 1.902</p> <h2>INCLUDED WITH THE DISTRIBUTION</h2>
<p>A wrapper script for parallelizing the grep binary. Hence, processing is done by the binary, not Perl. This wrapper resides under the bin directory.</p>

<pre>  mce_grep
      A wrapper script with support for the following C binaries.
      agrep, grep, egrep, fgrep, and tre-agrep
      Chunking may be applied either at the [file] level, for large
      file(s), or at the [list] level when parsing many files
      recursively.
      The gain in performance is noticeable for expensive patterns,
      especially with agrep and tre-agrep.
</pre> <h2>MCE EXAMPLES ON GITHUB</h2>
<p>The examples directory, beginning with 1.700, is maintained separately at a GitHub repository &lt;https://github.com/marioroy/mce-examples&gt; and no longer included with the Perl MCE distribution.</p> <h2>PROCESSING INPUT DATA</h2>
<p>The next section describes ways to process input data in MCE.</p> <h3>CHUNK_SIZE =&gt; 1 (in essence, disabling chunking)</h3>
<p>Imagine a long running process and wanting to parallelize an array against a pool of workers. The sequence option may be used if simply wanting to loop through a sequence of numbers instead.</p>
<p>Below, a callback function is used for displaying results. The logic shows how one can output results immediately while still preserving output order as if processing serially. The %tmp hash is a temporary cache for out-of-order results.</p>

<pre> use MCE;
 ## Return an iterator for preserving output order.
 sub preserve_order {
    my (%result_n, %result_d); my $order_id = 1;
    return sub {
       my ($chunk_id, $n, $data) = @_;
       $result_n{ $chunk_id } = $n;
       $result_d{ $chunk_id } = $data;
       while (1) {
          last unless exists $result_d{$order_id};
          printf &quot;n: %5d sqrt(n): %7.3f\n&quot;,
             $result_n{$order_id}, $result_d{$order_id};
          delete $result_n{$order_id};
          delete $result_d{$order_id};
          $order_id++;
       }
       return;
    };
 }
 ## Use $chunk_ref-&gt;[0] or $_ to retrieve the element.
 my @input_data = (0 .. 18000 - 1);
 my $mce = MCE-&gt;new(
    gather =&gt; preserve_order, input_data =&gt; \@input_data,
    chunk_size =&gt; 1, max_workers =&gt; 3,
    user_func =&gt; sub {
       my ($mce, $chunk_ref, $chunk_id) = @_;
       MCE-&gt;gather($chunk_id, $_, sqrt($_));
    }
 );
 $mce-&gt;run;
</pre>
<p>This does the same thing using the foreach &quot;sugar&quot; method.</p>

<pre> use MCE;
 sub preserve_order {
    ...
 }
 my $mce = MCE-&gt;new(
    chunk_size =&gt; 1, max_workers =&gt; 3,
    gather =&gt; preserve_order
 );
 ## Use $chunk_ref-&gt;[0] or $_ to retrieve the element.
 my @input_data = (0 .. 18000 - 1);
 $mce-&gt;foreach( \@input_data, sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    MCE-&gt;gather($chunk_id, $_, sqrt($_));
 });
</pre>
<p>The 2 examples described above were done using the Core API. MCE 1.5 comes with several models. The MCE::Loop model is used below.</p>

<pre> use MCE::Loop;
 sub preserve_order {
    ...
 }
 MCE::Loop-&gt;init(
    chunk_size =&gt; 1, max_workers =&gt; 3,
    gather =&gt; preserve_order
 );
 ## Use $chunk_ref-&gt;[0] or $_ to retrieve the element.
 my @input_data = (0 .. 18000 - 1);
 mce_loop {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    MCE-&gt;gather($chunk_id, $_, sqrt($_));
 } @input_data;
 MCE::Loop-&gt;finish;
</pre> <h3>CHUNKING INPUT DATA</h3>
<p>Chunking has the effect of reducing IPC overhead by many folds. A chunk containing $chunk_size items is sent to the next available worker.</p>

<pre> use MCE;
 ## Return an iterator for preserving output order.
 sub preserve_order {
    my (%result_n, %result_d, $size); my $order_id = 1;
    return sub {
       my ($chunk_id, $n_ref, $data_ref) = @_;
       $result_n{ $chunk_id } = $n_ref;
       $result_d{ $chunk_id } = $data_ref;
       while (1) {
          last unless exists $result_d{$order_id};
          $size = @{ $result_d{$order_id} };
          for (0 .. $size - 1) {
             printf &quot;n: %5d sqrt(n): %7.3f\n&quot;,
                $result_n{$order_id}-&gt;[$_], $result_d{$order_id}-&gt;[$_];
          }
          delete $result_n{$order_id};
          delete $result_d{$order_id};
          $order_id++;
       }
       return;
    };
 }
 ## Chunking requires one to loop inside the code block.
 my @input_data = (0 .. 18000 - 1);
 my $mce = MCE-&gt;new(
    gather =&gt; preserve_order, input_data =&gt; \@input_data,
    chunk_size =&gt; 500, max_workers =&gt; 3,
    user_func =&gt; sub {
       my ($mce, $chunk_ref, $chunk_id) = @_;
       my (@n, @result);
       foreach ( @{ $chunk_ref } ) {
          push @n, $_;
          push @result, sqrt($_);
       }
       MCE-&gt;gather($chunk_id, \@n, \@result);
    }
 );
 $mce-&gt;run;
</pre>
<p>This does the same thing using the forchunk &quot;sugar&quot; method.</p>

<pre> use MCE;
 sub preserve_order {
    ...
 }
 my $mce = MCE-&gt;new(
    chunk_size =&gt; 500, max_workers =&gt; 3,
    gather =&gt; preserve_order
 );
 ## Chunking requires one to loop inside the code block.
 my @input_data = (0 .. 18000 - 1);
 $mce-&gt;forchunk( \@input_data, sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    my (@n, @result);
    foreach ( @{ $chunk_ref } ) {
       push @n, $_;
       push @result, sqrt($_);
    }
    MCE-&gt;gather($chunk_id, \@n, \@result);
 });
</pre>
<p>Finally, chunking with the MCE::Loop model.</p>

<pre> use MCE::Loop;
 sub preserve_order {
    ...
 }
 MCE::Loop-&gt;init(
    chunk_size =&gt; 500, max_workers =&gt; 3,
    gather =&gt; preserve_order
 );
 ## Chunking requires one to loop inside the code block.
 my @input_data = (0 .. 18000 - 1);
 mce_loop {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    my (@n, @result);
    foreach ( @{ $chunk_ref } ) {
       push @n, $_;
       push @result, sqrt($_);
    }
    MCE-&gt;gather($chunk_id, \@n, \@result);
 } @input_data;
 MCE::Loop-&gt;finish;
</pre> <h2>DEMO APPLYING SEQUENCES WITH USER_TASKS</h2>
<p>The following is an extract from the seq_demo.pl example included with MCE. Think of having several MCEs running in parallel. The sequence and chunk_size options may be specified uniquely per each task.</p>
<p>The input scalar $_ (not shown below) contains the same value as $seq_n in user_func.</p>

<pre> use MCE;
 use Time::HiRes 'sleep';
 ## Run with seq_demo.pl | sort
 sub user_func {
    my ($mce, $seq_n, $chunk_id) = @_;
    my $wid      = MCE-&gt;wid;
    my $task_id  = MCE-&gt;task_id;
    my $task_wid = MCE-&gt;task_wid;
    if (ref $seq_n eq 'ARRAY') {
       ## seq_n or $_ is an array reference when chunk_size &gt; 1
       foreach (@{ $seq_n }) {
          MCE-&gt;printf(
             &quot;task_id %d: seq_n %s: chunk_id %d: wid %d: task_wid %d\n&quot;,
             $task_id,    $_,       $chunk_id,   $wid,   $task_wid
          );
       }
    }
    else {
       MCE-&gt;printf(
          &quot;task_id %d: seq_n %s: chunk_id %d: wid %d: task_wid %d\n&quot;,
          $task_id,    $seq_n,   $chunk_id,   $wid,   $task_wid
       );
    }
    sleep 0.003;
    return;
 }
 ## Each task can be configured uniquely.
 my $mce = MCE-&gt;new(
    user_tasks =&gt; [{
       max_workers =&gt; 2,
       chunk_size  =&gt; 1,
       sequence    =&gt; { begin =&gt; 11, end =&gt; 19, step =&gt; 1 },
       user_func   =&gt; \&amp;user_func
    },{
       max_workers =&gt; 2,
       chunk_size  =&gt; 5,
       sequence    =&gt; { begin =&gt; 21, end =&gt; 29, step =&gt; 1 },
       user_func   =&gt; \&amp;user_func
    },{
       max_workers =&gt; 2,
       chunk_size  =&gt; 3,
       sequence    =&gt; { begin =&gt; 31, end =&gt; 39, step =&gt; 1 },
       user_func   =&gt; \&amp;user_func
    }]
 );
 $mce-&gt;run;
 -- Output
 task_id 0: seq_n 11: chunk_id 1: wid 2: task_wid 2
 task_id 0: seq_n 12: chunk_id 2: wid 1: task_wid 1
 task_id 0: seq_n 13: chunk_id 3: wid 2: task_wid 2
 task_id 0: seq_n 14: chunk_id 4: wid 1: task_wid 1
 task_id 0: seq_n 15: chunk_id 5: wid 2: task_wid 2
 task_id 0: seq_n 16: chunk_id 6: wid 1: task_wid 1
 task_id 0: seq_n 17: chunk_id 7: wid 2: task_wid 2
 task_id 0: seq_n 18: chunk_id 8: wid 1: task_wid 1
 task_id 0: seq_n 19: chunk_id 9: wid 2: task_wid 2
 task_id 1: seq_n 21: chunk_id 1: wid 3: task_wid 1
 task_id 1: seq_n 22: chunk_id 1: wid 3: task_wid 1
 task_id 1: seq_n 23: chunk_id 1: wid 3: task_wid 1
 task_id 1: seq_n 24: chunk_id 1: wid 3: task_wid 1
 task_id 1: seq_n 25: chunk_id 1: wid 3: task_wid 1
 task_id 1: seq_n 26: chunk_id 2: wid 4: task_wid 2
 task_id 1: seq_n 27: chunk_id 2: wid 4: task_wid 2
 task_id 1: seq_n 28: chunk_id 2: wid 4: task_wid 2
 task_id 1: seq_n 29: chunk_id 2: wid 4: task_wid 2
 task_id 2: seq_n 31: chunk_id 1: wid 5: task_wid 1
 task_id 2: seq_n 32: chunk_id 1: wid 5: task_wid 1
 task_id 2: seq_n 33: chunk_id 1: wid 5: task_wid 1
 task_id 2: seq_n 34: chunk_id 2: wid 6: task_wid 2
 task_id 2: seq_n 35: chunk_id 2: wid 6: task_wid 2
 task_id 2: seq_n 36: chunk_id 2: wid 6: task_wid 2
 task_id 2: seq_n 37: chunk_id 3: wid 5: task_wid 1
 task_id 2: seq_n 38: chunk_id 3: wid 5: task_wid 1
 task_id 2: seq_n 39: chunk_id 3: wid 5: task_wid 1
</pre> <h2>GLOBALLY SCOPED VARIABLES AND MCE MODELS</h2>
<p>It is possible that Perl may create a new code ref on subsequent runs causing MCE models to re-spawn. One solution to this is to declare global variables, referenced by workers, with &quot;our&quot; instead of &quot;my&quot;.</p>
<p>Let's take a look. The $i variable is declared with my and being reference in both user_begin and mce_loop blocks. This will cause Perl to create a new code ref for mce_loop on subsequent runs.</p>

<pre> use MCE::Loop;
 my $i = 0;   ## &lt;-- this is the reason, try our instead
 MCE::Loop-&gt;init(
    user_begin =&gt; sub {
       print &quot;process_id: $$\n&quot; if MCE-&gt;wid == 1;
       $i++;
    },
    chunk_size =&gt; 1, max_workers =&gt; 'auto',
 );
 for (1..2) {
    ## Perl creates another code block ref causing workers
    ## to re-spawn on subsequent runs.
    print &quot;\n&quot;; mce_loop { print &quot;$i: $_\n&quot; } 1..4;
 }
 MCE::Loop-&gt;finish;
 -- Output
 process_id: 51380
 1: 1
 1: 2
 1: 3
 1: 4
 process_id: 51388
 1: 1
 1: 2
 1: 3
 1: 4
</pre>
<p>By making the one line change, we see that workers persist for the duration of the script.</p>

<pre> use MCE::Loop;
 our $i = 0;  ## &lt;-- changed my to our
 MCE::Loop-&gt;init(
    user_begin =&gt; sub {
       print &quot;process_id: $$\n&quot; if MCE-&gt;wid == 1;
       $i++;
    },
    chunk_size =&gt; 1, max_workers =&gt; 'auto',
 );
 for (1..2) {
    ## Workers persist between runs. No re-spawning.
    print &quot;\n&quot;; mce_loop { print &quot;$i: $_\n&quot; } 1..4;
 }
 -- Output
 process_id: 51457
 1: 1
 1: 2
 1: 4
 1: 3
 process_id: 51457
 2: 1
 2: 2
 2: 3
 2: 4
</pre>
<p>One may alternatively specify a code reference to existing routines for user_begin and mce_loop. Take notice of the comma after \&amp;_func though.</p>

<pre> use MCE::Loop;
 my $i = 0;  ## my (ok)
 sub _begin {
    print &quot;process_id: $$\n&quot; if MCE-&gt;wid == 1;
    $i++;
 }
 sub _func {
    print &quot;$i: $_\n&quot;;
 }
 MCE::Loop-&gt;init(
    user_begin =&gt; \&amp;_begin,
    chunk_size =&gt; 1, max_workers =&gt; 'auto',
 );
 for (1..2) {
    print &quot;\n&quot;; mce_loop \&amp;_func, 1..4;
 }
 MCE::Loop-&gt;finish;
 -- Output
 process_id: 51626
 1: 1
 1: 2
 1: 3
 1: 4
 process_id: 51626
 2: 1
 2: 2
 2: 3
 2: 4
</pre> <h2>MANDELBROT DEMONSTRATION</h2>
<p>For the next demonstration, MCE::Relay allows a section of code to run serially and orderly between workers. Relay capabilities is enabled with the &quot;init_relay&quot; option, which loads MCE::Relay.</p>

<pre> # perl mandelbrot.pl 16000 &gt; image.pbm
 # outputs a pbm binary to STDOUT
 # The Computer Language Benchmarks Game
 # https://benchmarksgame-team.pages.debian.net/benchmarksgame/
 #
 # Started with:
 # C#  : Adapted by Antti Lankila from Isaac Gouy's implementation
 # Perl: Contributed by Mykola Zubach
 #
 # MCE::Loop version by Mario Roy
 # requires MCE 1.807+
 use strict;
 use warnings;
 use MCE::Loop;
 use constant MAXITER =&gt; 50;
 use constant LIMIT   =&gt; 4.0;
 use constant XMIN    =&gt; -1.5;
 use constant YMIN    =&gt; -1.0;
 my ( $w, $h, $m, $invN );
 sub draw_lines {
    my ( $y1, $y2 ) = @_;
    my @result;
    # Workers run simultaneously, in parallel.
    for my $y ( $y1 .. $y2 ) {
       my ( $bits, $xcounter, @line ) = ( 0, 0 );
       my $Ci = $y * $invN + YMIN;
       for my $x ( 0 .. $w - 1 ) {
          my ( $Zr, $Zi, $Tr, $Ti ) = ( 0, 0, 0, 0 );
          my $Cr = $x * $invN + XMIN;
          $bits = $bits &lt;&lt; 1;
          for ( 1 .. MAXITER ) {
             $Zi = $Zi * 2 * $Zr + $Ci;
             $Zr = $Tr - $Ti + $Cr;
             $Ti = $Zi * $Zi, $Tr = $Zr * $Zr;
             $bits |= 1, last if ( $Tr + $Ti &gt; LIMIT );
          }
          if ( ++$xcounter == 8 ) {
             push @line, $bits ^ 0xff;
             $bits = $xcounter = 0;
          }
       }
       if ( $xcounter ) {
          push @line, ( $bits &lt;&lt; ( 8 - $xcounter ) ) ^ 0xff;
       }
       push @result, pack 'C*', @line;
    }
    # Statements between lock &amp; unlock are processed serially &amp; orderly.
    MCE-&gt;relay_lock;
    print @result;          # Workers display upper-half only.
    MCE-&gt;gather( @result ); # Gather lines for the manager-process.
    MCE-&gt;relay_unlock;
 }
 ## MAIN()
 # Important, must flush output immediately.
 $| = 1; binmode STDOUT;
 $w = $h = shift || 200;
 $m = int( $h / 2 );
 $invN = 2 / $w;
 print &quot;P4\n$w $h\n&quot;; # PBM image header.
 # Workers display upper-half only. Also, lines are gathered to be
 # displayed later by the manager-process after running.
 MCE::Loop-&gt;init(
    init_relay  =&gt; 0, # Enables MCE::Relay capabilities if defined.
    max_workers =&gt; 4,
    bounds_only =&gt; 1,
 );
 my @upper = mce_loop_s { draw_lines( $_[1][0], $_[1][1] ) } 0, $m;
 MCE::Loop-&gt;finish;
 # Remove first and last lines from the upper half.
 # Then, output bottom half.
 shift @upper, pop @upper;
 print reverse @upper;
</pre> <h2>MONTE CARLO SIMULATION</h2>
<p>There is an article on the web (search for comp.lang.perl.misc MCE) suggesting that MCE::Examples does not cover a simple simulation scenario. This section demonstrates just that.</p>
<p>The serial code is based off the one by &quot;gamo&quot;. A sleep is added to imitate extra CPU time. The while loop is wrapped within a for loop to run 10 times. The random number generator is seeded as well.</p>

<pre> use Time::HiRes qw/sleep time/;
 srand 5906;
 my ($var, $foo, $bar) = (1, 2, 3);
 my ($r, $a, $b);
 my $start = time;
 for (1..10) {
    while (1) {
       $r = rand;
       $a = $r * ($var + $foo + $bar);
       $b = sqrt($var + $foo + $bar);
       last if ($a &lt; $b + 0.001 &amp;&amp; $a &gt; $b - 0.001);
       sleep 0.002;
    }
    print &quot;$r -&gt; $a\n&quot;;
 }
 my $end = time;
 printf {*STDERR} &quot;\n## compute time: %0.03f secs\n\n&quot;, $end - $start;
 -- Output
 0.408246276657106 -&gt; 2.44947765994264
 0.408099657137821 -&gt; 2.44859794282693
 0.408285842931324 -&gt; 2.44971505758794
 0.408342292008765 -&gt; 2.45005375205259
 0.408333076522673 -&gt; 2.44999845913604
 0.408344266898869 -&gt; 2.45006560139321
 0.408084104120526 -&gt; 2.44850462472316
 0.408197400014714 -&gt; 2.44918440008828
 0.408344783704855 -&gt; 2.45006870222913
 0.408248062985479 -&gt; 2.44948837791287
 ## compute time: 93.049 secs
</pre>
<p>Next, we'd do the same with MCE. The demonstration requires at least MCE 1.509 to run properly. Folks on prior releases (1.505 - 1.508) will not see output for the 2nd run and beyond.</p>

<pre> use Time::HiRes qw/sleep time/;
 use MCE::Loop;
 srand 5906;
 ## Configure MCE. Move common variables inside the user_begin
 ## block when not needed by the manager process.
 MCE::Loop-&gt;init(
    user_begin =&gt; sub {
       use vars qw($var $foo $bar);
       our ($var, $foo, $bar) = (1, 2, 3);
    },
    chunk_size =&gt; 1, max_workers =&gt; 'auto',
    input_data =&gt; \&amp;_input, gather =&gt; \&amp;_gather
 );
 ## Callback functions.
 my ($done, $r, $a);
 sub _input {
    return if $done;
    return rand;
 }
 sub _gather {
    my ($_r, $_a, $_b) = @_;
    return if $done;
    if ($_a &lt; $_b + 0.001 &amp;&amp; $_a &gt; $_b - 0.001) {
       ($done, $r, $a) = (1, $_r, $_a);
    }
    return;
 }
 ## Compute in parallel.
 my $start = time;
 for (1..10) {
    $done = 0;      ## Reset $done before running
    mce_loop {
     # my ($mce, $chunk_ref, $chunk_id) = @_;
     # my $r = $chunk_ref-&gt;[0];
       my $r = $_;  ## Valid due to chunk_size =&gt; 1
       my $a = $r * ($var + $foo + $bar);
       my $b = sqrt($var + $foo + $bar);
       MCE-&gt;gather($r, $a, $b);
       sleep 0.002;
    };
    print &quot;$r -&gt; $a\n&quot;;
 }
 printf &quot;\n## compute time: %0.03f secs\n\n&quot;, time - $start;
 -- Output
 0.408246276657106 -&gt; 2.44947765994264
 0.408099657137821 -&gt; 2.44859794282693
 0.408285842931324 -&gt; 2.44971505758794
 0.408342292008765 -&gt; 2.45005375205259
 0.408333076522673 -&gt; 2.44999845913604
 0.408344266898869 -&gt; 2.45006560139321
 0.408084104120526 -&gt; 2.44850462472316
 0.408197400014714 -&gt; 2.44918440008828
 0.408344783704855 -&gt; 2.45006870222913
 0.408248062985479 -&gt; 2.44948837791287
 ## compute time: 12.990 secs
</pre>
<p>Well, there you have it. MCE is able to complete the same simulation many times faster.</p> <h2>MANY WORKERS RUNNING IN PARALLEL</h2>
<p>There are occasions when one wants several workers to run in parallel without having to specify input_data or sequence. These two options are optional in MCE. The &quot;do&quot; and &quot;sendto&quot; methods, for sending data to the manager process, are demonstrated below. Both process serially by the manager process on a first come, first serve basis.</p>

<pre> use MCE::Flow max_workers =&gt; 4;
 sub report_stats {
    my ($wid, $msg, $h_ref) = @_;
    print &quot;Worker $wid says $msg: &quot;, $h_ref-&gt;{&quot;counter&quot;}, &quot;\n&quot;;
 }
 mce_flow sub {
    my ($mce) = @_;
    my $wid = MCE-&gt;wid;
    if ($wid == 1) {
       my %h = (&quot;counter&quot; =&gt; 0);
       while (1) {
          $h{&quot;counter&quot;} += 1;
          MCE-&gt;do(&quot;report_stats&quot;, $wid, &quot;Hey there&quot;, \%h);
          last if ($h{&quot;counter&quot;} == 4);
          sleep 2;
       }
    }
    else {
       my %h = (&quot;counter&quot; =&gt; 0);
       while (1) {
          $h{&quot;counter&quot;} += 1;
          MCE-&gt;do(&quot;report_stats&quot;, $wid, &quot;Welcome..&quot;, \%h);
          last if ($h{&quot;counter&quot;} == 2);
          sleep 4;
       }
    }
    MCE-&gt;print(\*STDERR, &quot;Worker $wid is exiting\n&quot;);
 };
 -- Output
 Note how worker 2 comes first in the 2nd run below.
 $ ./demo.pl
 Worker 1 says Hey there: 1
 Worker 2 says Welcome..: 1
 Worker 3 says Welcome..: 1
 Worker 4 says Welcome..: 1
 Worker 1 says Hey there: 2
 Worker 2 says Welcome..: 2
 Worker 3 says Welcome..: 2
 Worker 1 says Hey there: 3
 Worker 2 is exiting
 Worker 3 is exiting
 Worker 4 says Welcome..: 2
 Worker 4 is exiting
 Worker 1 says Hey there: 4
 Worker 1 is exiting
 $ ./demo.pl
 Worker 2 says Welcome..: 1
 Worker 1 says Hey there: 1
 Worker 4 says Welcome..: 1
 Worker 3 says Welcome..: 1
 Worker 1 says Hey there: 2
 Worker 2 says Welcome..: 2
 Worker 4 says Welcome..: 2
 Worker 3 says Welcome..: 2
 Worker 2 is exiting
 Worker 4 is exiting
 Worker 1 says Hey there: 3
 Worker 3 is exiting
 Worker 1 says Hey there: 4
 Worker 1 is exiting
</pre> <h2>TESTING AND CAPTURING OUTPUT</h2>
<p>Capturing &quot;STDERR&quot; and &quot;STDOUT&quot; is possible with App::Cmd::Tester. MCE v1.708 or later is required to run the demonstration.</p>

<pre> use App::Cmd::Tester;
 use MCE;
 my $mce = MCE-&gt;new(
    max_workers =&gt; 4,
    user_func =&gt; sub {
       my $wid = MCE-&gt;wid;
       # MCE-&gt;sendto('stderr', &quot;$wid: sendto err\n&quot;);
       # MCE-&gt;sendto(\*STDERR, &quot;$wid: sendto err\n&quot;);
         MCE-&gt;print(\*STDERR, &quot;$wid: print err\n&quot;);
       # MCE-&gt;sendto('stdout', &quot;$wid: sendto out\n&quot;);
       # MCE-&gt;sendto(\*STDOUT, &quot;$wid: sendto out\n&quot;);
       # MCE-&gt;print(\*STDOUT, &quot;$wid: print out\n&quot;);
         MCE-&gt;print(&quot;$wid: print out\n&quot;);
    }
 );
 my $result = test_app(
    $mce =&gt; []
 );
 print &quot;# stderr\n&quot;;
 print $result-&gt;stderr;
 print &quot;\n&quot;;
 print &quot;# stdout\n&quot;;
 print $result-&gt;stdout;
 print &quot;\n&quot;;
 print &quot;# output\n&quot;;
 print $result-&gt;output;
 print &quot;\n&quot;;
 print &quot;# exit code\n&quot;;
 print $result-&gt;exit_code;
 print &quot;\n\n&quot;;
 -- Output
 # stderr
 3: print err
 4: print err
 1: print err
 2: print err
 # stdout
 3: print out
 4: print out
 1: print out
 2: print out
 # output
 3: print err
 3: print out
 4: print err
 1: print err
 4: print out
 1: print out
 2: print err
 2: print out
 # exit code
 0
</pre>
<p>The next demonstration captures a sequence of numbers orderly. The slot name for &quot;IO::TieCombine&quot; must be &quot;stdout&quot; or &quot;stderr&quot; for MCE-&gt;print to work.</p>

<pre> use MCE::Flow;
 use MCE::Candy;
 use IO::TieCombine;
 my $hub = IO::TieCombine-&gt;new;
 {
    tie local *STDOUT, $hub, 'stdout';
    MCE::Flow-&gt;init(
       max_workers =&gt; 4,
       chunk_size  =&gt; 500,
       bounds_only =&gt; 1,
       gather      =&gt; MCE::Candy::out_iter_fh(\*STDOUT),
    );
    mce_flow_s sub {
       my ($mce, $seq, $chunk_id) = @_;
       my $output = '';
       for my $n ( $seq-&gt;[0] .. $seq-&gt;[1] ) {
          $output .= &quot;$n\n&quot;;
       }
       # do this if output order is not required
       # $mce-&gt;print(\*STDOUT, $output);
       # or this if preserving output order is desired
         $mce-&gt;gather($chunk_id, $output);
    }, 1, 100000;
    MCE::Flow-&gt;finish;
 }
 my $content = $hub-&gt;slot_contents('stdout');
 my $answer  = join(&quot;&quot;, map { &quot;$_\n&quot; } 1..100000);
 if ($content eq $answer) {
    print &quot;ordered: yes\n&quot;;
 } else {
    print &quot;ordered: no\n&quot;;
 }
 -- Output
 ordered: yes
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
 use Time::HiRes (); # include minimum dependencies for MCE
 use Storable ();
 use IO::FDPass ();  # optional: for MCE::Shared-&gt;condvar, handle, queue
 use Sereal ();      # optional: faster serialization, may omit Storable
 use MCE;
 my $mce = MCE-&gt;new(
    max_workers =&gt; 4,
    user_func =&gt; sub {
       print &quot;hello from &quot;, MCE-&gt;wid(), &quot;\n&quot;;
    }
 );
 $mce-&gt;run();
 threads-&gt;exit(0) if $INC{&quot;threads.pm&quot;};
</pre>
<p>With MCE::Shared 1.808 and later releases, MCE::Hobo works just the same. The following compiles fine on UNIX and the Windows platform.</p>

<pre> # https://metacpan.org/pod/PAR::Packer
 # https://metacpan.org/pod/pp
 #
 #   pp -o demo.exe demo.pl
 #   ./demo.exe
 use strict;
 use warnings;
 use if $^O eq &quot;MSWin32&quot;, &quot;threads&quot;;
 use if $^O eq &quot;MSWin32&quot;, &quot;threads::shared&quot;;
 use Time::HiRes (); # include minimum dependencies for MCE::Hobo
 use Storable ();
 use IO::FDPass ();  # optional: for MCE::Shared-&gt;condvar, handle, queue
 use Sereal ();      # optional: faster serialization, may omit Storable
 use MCE::Hobo;      # 1.808 or later on Windows
 use MCE::Shared;
 my $seq_a = MCE::Shared-&gt;sequence( 1, 30 );
 sub task {
    my ( $id ) = @_;
    while ( defined ( my $num = $seq_a-&gt;next ) ) {
       print &quot;$id: $num\n&quot;;
    }
 }
 MCE::Hobo-&gt;new( \&amp;task, $_ ) for 1 .. 2;
 MCE::Hobo-&gt;waitall;
 threads-&gt;exit(0) if $INC{&quot;threads.pm&quot;};
</pre> <h2>FCGI::PROCMANAGER DEMONSTRATIONS</h2>
<p>The demonstrations requires MCE 1.804 to run. Otherwise, the MCE &quot;posix_exit&quot; option must be specified and set to 1. This applies to UNIX only and set automatically in 1.804 when &quot;(F)CGI.pm&quot; is present.</p>

<pre> #!/usr/bin/perl
 # http://127.0.0.1/cgi-bin/test_mce1.fcgi
 # http://127.0.0.1/cgi-bin/test_mce1.fcgi?size=8
 use strict;
 use warnings;
 use MCE::Map max_workers =&gt; 3;
 use CGI::Fast;
 use FCGI::ProcManager;
 my $count = 0;
 my $proc_manager = FCGI::ProcManager-&gt;new({ n_processes =&gt; 4 });
 $proc_manager-&gt;pm_manage();
 while ( my $query = CGI::Fast-&gt;new() ) {
    $proc_manager-&gt;pm_pre_dispatch();
    print &quot;Content-type: text/html\r\n\r\n&quot;;
    print &quot;$$: &quot;, ++$count, &quot;&lt;br&gt;\n&quot;;
    print &quot;&lt;hr&gt;\n&quot;;
    print &quot;$_ = $ENV{$_}&lt;br&gt;\n&quot; foreach sort keys %ENV;
    print &quot;&lt;hr&gt;\n&quot;;
    my %params;
    foreach ( sort $query-&gt;param() ) {
       $params{$_} = $query-&gt;param($_);
       print $_, &quot; = &quot;, $params{$_}, &quot;&lt;br&gt;\n&quot;;
    }
    print &quot;&lt;hr&gt;\n&quot;;
    my @ret = mce_map { &quot;$$: &quot;.( $_ * 2 ) } 1 .. $params{'size'} || 8;
    print join(&quot;&lt;br&gt;\n&quot;, @ret), &quot;&lt;br&gt;\n&quot;;
    $proc_manager-&gt;pm_post_dispatch();
 }
</pre>
<p>Initializing MCE options before calling &quot;pm_manage&quot; is not recommended. The following is one way to do it and does the same thing.</p>

<pre> #!/usr/bin/perl
 # http://127.0.0.1/cgi-bin/test_mce2.fcgi
 # http://127.0.0.1/cgi-bin/test_mce2.fcgi?size=8
 use strict;
 use warnings;
 use MCE::Map;
 use CGI::Fast;
 use FCGI::ProcManager;
 my ($first_time, $count) = (1, 0);
 my $proc_manager = FCGI::ProcManager-&gt;new({ n_processes =&gt; 4 });
 $proc_manager-&gt;pm_manage();
 while ( my $query = CGI::Fast-&gt;new() ) {
    $proc_manager-&gt;pm_pre_dispatch();
    print &quot;Content-type: text/html\r\n\r\n&quot;;
    print &quot;$$: &quot;, ++$count, &quot;&lt;br&gt;\n&quot;;
    print &quot;&lt;hr&gt;\n&quot;;
    print &quot;$_ = $ENV{$_}&lt;br&gt;\n&quot; foreach sort keys %ENV;
    print &quot;&lt;hr&gt;\n&quot;;
    my %params;
    foreach ( sort $query-&gt;param() ) {
       $params{$_} = $query-&gt;param($_);
       print $_, &quot; = &quot;, $params{$_}, &quot;&lt;br&gt;\n&quot;;
    }
    print &quot;&lt;hr&gt;\n&quot;;
    if ( $first_time ) {
       MCE::Map-&gt;init( max_workers =&gt; 3 );
    }
    my @ret = mce_map { &quot;$$: &quot;.( $_ * 2 ) } 1 .. $params{'size'} || 8;
    print join(&quot;&lt;br&gt;\n&quot;, @ret), &quot;&lt;br&gt;\n&quot;;
    $proc_manager-&gt;pm_post_dispatch();
 }
</pre>
<p>Sharing data is possible via &quot;MCE::Shared&quot; between &quot;FCGI&quot; and &quot;MCE&quot; workers. The following is a demonstration utilizing a shared counter variable which increments by one regardless of the &quot;FCGI&quot; worker serving the request.</p>

<pre> #!/usr/bin/perl
 # http://127.0.0.1/cgi-bin/test_mce3.fcgi
 # http://127.0.0.1/cgi-bin/test_mce3.fcgi?size=8
 use strict;
 use warnings;
 use MCE::Map;
 use MCE::Shared;
 use CGI::Fast;
 use FCGI::ProcManager;
 # Shared variables must be defined before FCGI::ProcManager.
 my $count = MCE::Shared-&gt;scalar( 0 );
 my $first_time = 1;
 my $proc_manager = FCGI::ProcManager-&gt;new({ n_processes =&gt; 4 });
 $proc_manager-&gt;pm_manage();
 # Optional, the following statement must come after $pm-&gt;pm_manage.
 MCE::Shared-&gt;init(); # enables shared parallel-IPC capabilities
 while ( my $query = CGI::Fast-&gt;new() ) {
    $proc_manager-&gt;pm_pre_dispatch();
    print &quot;Content-type: text/html\r\n\r\n&quot;;
    print &quot;$$: &quot;, $count-&gt;incr(), &quot;&lt;br&gt;\n&quot;;
    print &quot;&lt;hr&gt;\n&quot;;
    print &quot;$_ = $ENV{$_}&lt;br&gt;\n&quot; foreach sort keys %ENV;
    print &quot;&lt;hr&gt;\n&quot;;
    my %params;
    foreach ( sort $query-&gt;param() ) {
       $params{$_} = $query-&gt;param($_);
       print $_, &quot; = &quot;, $params{$_}, &quot;&lt;br&gt;\n&quot;;
    }
    print &quot;&lt;hr&gt;\n&quot;;
    if ( $first_time ) {
       MCE::Map-&gt;init( max_workers =&gt; 3 );
       $first_time = 0;
    }
    my @ret = mce_map { &quot;$$: &quot;.( $_ * 2 ) } 1 .. $params{'size'} || 8;
    print join(&quot;&lt;br&gt;\n&quot;, @ret), &quot;&lt;br&gt;\n&quot;;
    $proc_manager-&gt;pm_post_dispatch();
 }
</pre>
<p>Resetting the environment is helpful during development. The shared-manager process stops immediately upon receiving the &quot;TERM&quot; signal.</p>

<pre> killall -TERM perl-fcgi perl-fcgi-pm ; service httpd restart
</pre> <h2>TK DEMONSTRATIONS</h2>
<p>The demonstrations requires MCE 1.805 to run. Otherwise, the MCE &quot;posix_exit&quot; option must be specified and set to 1. This applies to UNIX only and set automatically in 1.805 when &quot;Tk.pm&quot; is present.</p>

<pre> #!/usr/bin/perl
 use strict;
 use warnings;
 use MCE;
 use Tk;
 my $mw = MainWindow-&gt;new( -title =&gt; 'MCE/Tk Test' );
 $mw-&gt;geometry( '300x300' );
 $mw-&gt;Button( -text =&gt; &quot;Test MCE&quot;, -command =&gt; \&amp;test_mce )-&gt;pack();
 my $frame = $mw-&gt;Frame-&gt;pack( -fill =&gt; 'x' );
 my $mce = MCE-&gt;new(
    max_workers =&gt; 4,
    user_func =&gt; sub {
       my @args = @{ MCE-&gt;user_args() };
       print MCE-&gt;pid(), &quot;: $_\n&quot;;
    },
 )-&gt;spawn;
 MainLoop;
 # Do not call $mce-&gt;shutdown on Windows ($^O eq 'MSWin32').
 # Workers terminate with the application.
 #
 # $mce-&gt;shutdown();
 print &quot;Exiting...\n&quot;;
 sub test_mce {
    $mce-&gt;process({
       user_args  =&gt; [ 'arg1', 'arg2', 'argN' ],
       input_data =&gt; [ 1 .. 10 ],
       chunk_size =&gt; 1,
    });
 }
</pre>
<p>The following demonstration does the same thing via MCE::Flow.</p>

<pre> #!/usr/bin/perl
 use strict;
 use warnings;
 use MCE::Flow max_workers =&gt; 4;
 use Tk;
 my $mw = MainWindow-&gt;new( -title =&gt; 'MCE/Tk Test' );
 $mw-&gt;geometry( '300x300' );
 $mw-&gt;Button( -text =&gt; &quot;Test MCE&quot;, -command =&gt; \&amp;test_mce )-&gt;pack();
 my $frame = $mw-&gt;Frame-&gt;pack( -fill =&gt; 'x' );
 sub task {
    my @args = @{ MCE-&gt;user_args() };
    print MCE-&gt;pid(), &quot;: $_\n&quot;;
 }
 MainLoop;
 print &quot;Exiting...\n&quot;;
 sub test_mce {
    MCE::Flow-&gt;init(
       user_args  =&gt; [ 'arg1', 'arg2', 'argN' ],
       chunk_size =&gt; 1
    );
    MCE::Flow-&gt;run( \&amp;task, [ 1 .. 10 ] );
 }
</pre>
<p>MCE::Hobo 1.804 or later is another possibility if running on a UNIX platform.</p>

<pre> #!/usr/bin/perl
 use strict;
 use warnings;
 use MCE::Hobo;
 use Tk;
 my $mw = MainWindow-&gt;new( -title =&gt; 'MCE/Tk Test' );
 $mw-&gt;geometry( '300x300' );
 $mw-&gt;Button( -text =&gt; &quot;Test MCE&quot;, -command =&gt; \&amp;test_mce )-&gt;pack();
 my $frame = $mw-&gt;Frame-&gt;pack( -fill =&gt; 'x' );
 sub task {
    my @args = @_;
    print MCE::Hobo-&gt;pid(), &quot;: $_\n&quot;;
 }
 MainLoop;
 print &quot;Exiting...\n&quot;;
 sub test_mce {
    MCE::Hobo-&gt;create(\&amp;task, 'arg1', 'arg2', 'argN') for ( 1 .. 4 );
    MCE::Hobo-&gt;waitall();
 }
</pre> <h2>INDEX</h2>
<p>MCE, MCE::Core</p> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>
