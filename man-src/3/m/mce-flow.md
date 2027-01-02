---
title: "MCE::Flow(3)"
name: "mce-flow"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-flow/"
description: "MCE::Flow – Parallel flow model for building creative applications"
---

<p>MCE::Flow – Parallel flow model for building creative applications</p> <h2>VERSION</h2>
<p>This document describes MCE::Flow version 1.902</p> <h2>DESCRIPTION</h2>
<p>MCE::Flow is great for writing custom apps to maximize on all available cores. This module was created to help one harness user_tasks within MCE.</p>
<p>It is trivial to parallelize with mce_stream shown below.</p>

<pre> ## Native map function
 my @a = map { $_ * 4 } map { $_ * 3 } map { $_ * 2 } 1..10000;
 ## Same as with MCE::Stream (processing from right to left)
 @a = mce_stream
      sub { $_ * 4 }, sub { $_ * 3 }, sub { $_ * 2 }, 1..10000;
 ## Pass an array reference to have writes occur simultaneously
 mce_stream \@a,
      sub { $_ * 4 }, sub { $_ * 3 }, sub { $_ * 2 }, 1..10000;
</pre>
<p>However, let's have MCE::Flow compute the same in parallel. MCE::Queue will be used for data flow among the sub-tasks.</p>

<pre> use MCE::Flow;
 use MCE::Queue;
</pre>
<p>This calls for preserving output order.</p>

<pre> sub preserve_order {
    my %tmp; my $order_id = 1; my $gather_ref = $_[0];
    @{ $gather_ref } = ();  ## clear the array (optional)
    return sub {
       my ($data_ref, $chunk_id) = @_;
       $tmp{$chunk_id} = $data_ref;
       while (1) {
          last unless exists $tmp{$order_id};
          push @{ $gather_ref }, @{ delete $tmp{$order_id++} };
       }
       return;
    };
 }
</pre>
<p>Two queues are needed for data flow between the 3 sub-tasks. Notice task_end and how the value from $task_name is used for determining which task has ended.</p>

<pre> my $b = MCE::Queue-&gt;new;
 my $c = MCE::Queue-&gt;new;
 sub task_end {
    my ($mce, $task_id, $task_name) = @_;
    if (defined $mce-&gt;{user_tasks}-&gt;[$task_id + 1]) {
       my $n_workers = $mce-&gt;{user_tasks}-&gt;[$task_id + 1]-&gt;{max_workers};
       if ($task_name eq 'a') {
          $b-&gt;enqueue((undef) x $n_workers);
       }
       elsif ($task_name eq 'b') {
          $c-&gt;enqueue((undef) x $n_workers);
       }
    }
    return;
 }
</pre>
<p>Next are the 3 sub-tasks. The first one reads input and begins the flow. The 2nd task dequeues, performs the calculation, and enqueues into the next. Finally, the last task calls the gather method.</p>
<p>Although serialization is done for you automatically, it is done here to save from double serialization. This is the fastest approach for passing data between sub-tasks. Thus, the least overhead.</p>

<pre> sub task_a {
    my @ans; my ($mce, $chunk_ref, $chunk_id) = @_;
    push @ans, map { $_ * 2 } @{ $chunk_ref };
    $b-&gt;enqueue(MCE-&gt;freeze([ \@ans, $chunk_id ]));
    return;
 }
 sub task_b {
    my ($mce) = @_;
    while (1) {
       my @ans; my $chunk = $b-&gt;dequeue;
       last unless defined $chunk;
       $chunk = MCE-&gt;thaw($chunk);
       push @ans, map { $_ * 3 } @{ $chunk-&gt;[0] };
       $c-&gt;enqueue(MCE-&gt;freeze([ \@ans, $chunk-&gt;[1] ]));
    }
    return;
 }
 sub task_c {
    my ($mce) = @_;
    while (1) {
       my @ans; my $chunk = $c-&gt;dequeue;
       last unless defined $chunk;
       $chunk = MCE-&gt;thaw($chunk);
       push @ans, map { $_ * 4 } @{ $chunk-&gt;[0] };
       MCE-&gt;gather(\@ans, $chunk-&gt;[1]);
    }
    return;
 }
</pre>
<p>In summary, MCE::Flow builds out a MCE instance behind the scene and starts running. The task_name (shown), max_workers, and use_threads options can take an anonymous array for specifying the values uniquely per each sub-task.</p>

<pre> my @a;
 mce_flow {
    task_name =&gt; [ 'a', 'b', 'c' ], task_end =&gt; \&amp;task_end,
    gather =&gt; preserve_order(\@a)
 }, \&amp;task_a, \&amp;task_b, \&amp;task_c, 1..10000;
 print &quot;@a\n&quot;;
</pre>
<p>If speed is not a concern and wanting to rid of all the MCE-&gt;freeze and MCE-&gt;thaw statements, simply enqueue and dequeue 2 items at a time. Or better yet, see MCE::Step introduced in MCE 1.506.</p>
<p>First, task_end must be updated. The number of undef(s) must match the number of workers times the dequeue count. Otherwise, the script will stall.</p>

<pre> sub task_end {
    ...
       if ($task_name eq 'a') {
        # $b-&gt;enqueue((undef) x $n_workers);
          $b-&gt;enqueue((undef) x ($n_workers * 2));
       }
       elsif ($task_name eq 'b') {
        # $c-&gt;enqueue((undef) x $n_workers);
          $c-&gt;enqueue((undef) x ($n_workers * 2));
       }
    ...
 }
</pre>
<p>Next, the 3 sub-tasks enqueuing and dequeuing 2 elements at a time.</p>

<pre> sub task_a {
    my @ans; my ($mce, $chunk_ref, $chunk_id) = @_;
    push @ans, map { $_ * 2 } @{ $chunk_ref };
    $b-&gt;enqueue(\@ans, $chunk_id);
    return;
 }
 sub task_b {
    my ($mce) = @_;
    while (1) {
       my @ans; my ($chunk_ref, $chunk_id) = $b-&gt;dequeue(2);
       last unless defined $chunk_ref;
       push @ans, map { $_ * 3 } @{ $chunk_ref };
       $c-&gt;enqueue(\@ans, $chunk_id);
    }
    return;
 }
 sub task_c {
    my ($mce) = @_;
    while (1) {
       my @ans; my ($chunk_ref, $chunk_id) = $c-&gt;dequeue(2);
       last unless defined $chunk_ref;
       push @ans, map { $_ * 4 } @{ $chunk_ref };
       MCE-&gt;gather(\@ans, $chunk_id);
    }
    return;
 }
</pre>
<p>Finally, run as usual.</p>

<pre> my @a;
 mce_flow {
    task_name =&gt; [ 'a', 'b', 'c' ], task_end =&gt; \&amp;task_end,
    gather =&gt; preserve_order(\@a)
 }, \&amp;task_a, \&amp;task_b, \&amp;task_c, 1..10000;
 print &quot;@a\n&quot;;
</pre> <h2>SYNOPSIS when CHUNK_SIZE EQUALS 1</h2>
<p>Although MCE::Loop may be preferred for running using a single code block, the text below also applies to this module, particularly for the first block.</p>
<p>All models in MCE default to 'auto' for chunk_size. The arguments for the block are the same as writing a user_func block using the Core API.</p>
<p>Beginning with MCE 1.5, the next input item is placed into the input scalar variable $_ when chunk_size equals 1. Otherwise, $_ points to $chunk_ref containing many items. Basically, line 2 below may be omitted from your code when using $_. One can call MCE-&gt;chunk_id to obtain the current chunk id.</p>

<pre> line 1:  user_func =&gt; sub {
 line 2:     my ($mce, $chunk_ref, $chunk_id) = @_;
 line 3:
 line 4:     $_ points to $chunk_ref-&gt;[0]
 line 5:        in MCE 1.5 when chunk_size == 1
 line 6:
 line 7:     $_ points to $chunk_ref
 line 8:        in MCE 1.5 when chunk_size  &gt; 1
 line 9:  }
</pre>
<p>Follow this synopsis when chunk_size equals one. Looping is not required from inside the first block. Hence, the block is called once per each item.</p>

<pre> ## Exports mce_flow, mce_flow_f, and mce_flow_s
 use MCE::Flow;
 MCE::Flow-&gt;init(
    chunk_size =&gt; 1
 );
 ## Array or array_ref
 mce_flow sub { do_work($_) }, 1..10000;
 mce_flow sub { do_work($_) }, \@list;
 ## Important; pass an array_ref for deeply input data
 mce_flow sub { do_work($_) }, [ [ 0, 1 ], [ 0, 2 ], ... ];
 mce_flow sub { do_work($_) }, \@deeply_list;
 ## File path, glob ref, IO::All::{ File, Pipe, STDIO } obj, or scalar ref
 ## Workers read directly and not involve the manager process
 mce_flow_f sub { chomp; do_work($_) }, &quot;/path/to/file&quot;; # efficient
 ## Involves the manager process, therefore slower
 mce_flow_f sub { chomp; do_work($_) }, $file_handle;
 mce_flow_f sub { chomp; do_work($_) }, $io;
 mce_flow_f sub { chomp; do_work($_) }, \$scalar;
 ## Sequence of numbers (begin, end [, step, format])
 mce_flow_s sub { do_work($_) }, 1, 10000, 5;
 mce_flow_s sub { do_work($_) }, [ 1, 10000, 5 ];
 mce_flow_s sub { do_work($_) }, {
    begin =&gt; 1, end =&gt; 10000, step =&gt; 5, format =&gt; undef
 };
</pre> <h2>SYNOPSIS when CHUNK_SIZE is GREATER THAN 1</h2>
<p>Follow this synopsis when chunk_size equals 'auto' or greater than 1. This means having to loop through the chunk from inside the first block.</p>

<pre> use MCE::Flow;
 MCE::Flow-&gt;init(           ## Chunk_size defaults to 'auto' when
    chunk_size =&gt; 'auto'    ## not specified. Therefore, the init
 );                         ## function may be omitted.
 ## Syntax is shown for mce_flow for demonstration purposes.
 ## Looping inside the block is the same for mce_flow_f and
 ## mce_flow_s.
 ## Array or array_ref
 mce_flow sub { do_work($_) for (@{ $_ }) }, 1..10000;
 mce_flow sub { do_work($_) for (@{ $_ }) }, \@list;
 ## Important; pass an array_ref for deeply input data
 mce_flow sub { do_work($_) for (@{ $_ }) }, [ [ 0, 1 ], [ 0, 2 ], ... ];
 mce_flow sub { do_work($_) for (@{ $_ }) }, \@deeply_list;
 ## Resembles code using the core MCE API
 mce_flow sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    for (@{ $chunk_ref }) {
       do_work($_);
    }
 }, 1..10000;
</pre>
<p>Chunking reduces the number of IPC calls behind the scene. Think in terms of chunks whenever processing a large amount of data. For relatively small data, choosing 1 for chunk_size is fine.</p> <h2>OVERRIDING DEFAULTS</h2>
<p>The following list options which may be overridden when loading the module.</p>

<pre> use Sereal qw( encode_sereal decode_sereal );
 use CBOR::XS qw( encode_cbor decode_cbor );
 use JSON::XS qw( encode_json decode_json );
 use MCE::Flow
     max_workers =&gt; 8,                # Default 'auto'
     chunk_size =&gt; 500,               # Default 'auto'
     tmp_dir =&gt; &quot;/path/to/app/tmp&quot;,   # $MCE::Signal::tmp_dir
     freeze =&gt; \&amp;encode_sereal,       # \&amp;Storable::freeze
     thaw =&gt; \&amp;decode_sereal,         # \&amp;Storable::thaw
     init_relay =&gt; 0,                 # Default undef; MCE 1.882+
     use_threads =&gt; 0,                # Default undef; MCE 1.882+
 ;
</pre>
<p>From MCE 1.8 onwards, Sereal 3.015+ is loaded automatically if available. Specify &quot;Sereal =&gt; 0&quot; to use Storable instead.</p>

<pre> use MCE::Flow Sereal =&gt; 0;
</pre> <h2>CUSTOMIZING MCE</h2>
<dl> 
<dt>MCE::Flow-&gt;init ( options )</dt> 
 
<dt>MCE::Flow::init { options }</dt> 

</dl>
<p>The init function accepts a hash of MCE options. Unlike with MCE::Stream, both gather and bounds_only options may be specified (not shown below).</p>
<p>In scalar context (API available since 1.897), call &quot;MCE::Flow-&quot;finish&gt; automatically upon leaving the scope or program.</p>

<pre> use MCE::Flow;
 my $guard = MCE::Flow-&gt;init(
    chunk_size =&gt; 1, max_workers =&gt; 4,
    user_begin =&gt; sub {
       print &quot;## &quot;, MCE-&gt;wid, &quot; started\n&quot;;
    },
    user_end =&gt; sub {
       print &quot;## &quot;, MCE-&gt;wid, &quot; completed\n&quot;;
    }
 );
 my %a = mce_flow sub { MCE-&gt;gather($_, $_ * $_) }, 1..100;
 print &quot;\n&quot;, &quot;@a{1..100}&quot;, &quot;\n&quot;;
 -- Output
 ## 3 started
 ## 2 started
 ## 4 started
 ## 1 started
 ## 2 completed
 ## 4 completed
 ## 3 completed
 ## 1 completed
 1 4 9 16 25 36 49 64 81 100 121 144 169 196 225 256 289 324 361
 400 441 484 529 576 625 676 729 784 841 900 961 1024 1089 1156
 1225 1296 1369 1444 1521 1600 1681 1764 1849 1936 2025 2116 2209
 2304 2401 2500 2601 2704 2809 2916 3025 3136 3249 3364 3481 3600
 3721 3844 3969 4096 4225 4356 4489 4624 4761 4900 5041 5184 5329
 5476 5625 5776 5929 6084 6241 6400 6561 6724 6889 7056 7225 7396
 7569 7744 7921 8100 8281 8464 8649 8836 9025 9216 9409 9604 9801
 10000
</pre>
<p>Like with MCE::Flow-&gt;init above, MCE options may be specified using an anonymous hash for the first argument. Notice how task_name, max_workers, and use_threads can take an anonymous array for setting uniquely per each code block.</p>
<p>Unlike MCE::Stream which processes from right-to-left, MCE::Flow begins with the first code block, thus processing from left-to-right.</p>

<pre> use threads;
 use MCE::Flow;
 my @a = mce_flow {
    task_name   =&gt; [ 'a', 'b', 'c' ],
    max_workers =&gt; [  3,   4,   2, ],
    use_threads =&gt; [  1,   0,   0, ],
    user_end =&gt; sub {
       my ($mce, $task_id, $task_name) = @_;
       MCE-&gt;print(&quot;$task_id - $task_name completed\n&quot;);
    },
    task_end =&gt; sub {
       my ($mce, $task_id, $task_name) = @_;
       MCE-&gt;print(&quot;$task_id - $task_name ended\n&quot;);
    }
 },
 sub { sleep 1; },   ## 3 workers, named a
 sub { sleep 2; },   ## 4 workers, named b
 sub { sleep 3; };   ## 2 workers, named c
 -- Output
 0 - a completed
 0 - a completed
 0 - a completed
 0 - a ended
 1 - b completed
 1 - b completed
 1 - b completed
 1 - b completed
 1 - b ended
 2 - c completed
 2 - c completed
 2 - c ended
</pre> <h2>API DOCUMENTATION</h2>
<p>Although input data is optional for MCE::Flow, the following assumes chunk_size equals 1 in order to demonstrate all the possibilities for providing input data.</p>
<dl> 
<dt>MCE::Flow-&gt;run ( sub { code }, list )</dt> 
 
<dt>mce_flow sub { code }, list</dt> 

</dl>
<p>Input data may be defined using a list, an array ref, or a hash ref.</p>
<p>Unlike MCE::Loop, Map, and Grep which take a block as &quot;{ ... }&quot;, Flow takes a &quot;sub { ... }&quot; or a code reference. The other difference is that the comma is needed after the block.</p>

<pre> # $_ contains the item when chunk_size =&gt; 1
 mce_flow sub { do_work($_) }, 1..1000;
 mce_flow sub { do_work($_) }, \@list;
 # Important; pass an array_ref for deeply input data
 mce_flow sub { do_work($_) }, [ [ 0, 1 ], [ 0, 2 ], ... ];
 mce_flow sub { do_work($_) }, \@deeply_list;
 # Chunking; any chunk_size =&gt; 1 or greater
 my %res = mce_flow sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    my %ret;
    for my $item (@{ $chunk_ref }) {
       $ret{$item} = $item * 2;
    }
    MCE-&gt;gather(%ret);
 },
 \@list;
 # Input hash; current API available since 1.828
 my %res = mce_flow sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    my %ret;
    for my $key (keys %{ $chunk_ref }) {
       $ret{$key} = $chunk_ref-&gt;{$key} * 2;
    }
    MCE-&gt;gather(%ret);
 },
 \%hash;
 # Unlike MCE::Loop, MCE::Flow doesn't need input to run
 mce_flow { max_workers =&gt; 4 }, sub {
    MCE-&gt;say( MCE-&gt;wid );
 };
 # ... and can run multiple tasks
 mce_flow {
    max_workers =&gt; [  1,   3  ],
    task_name   =&gt; [ 'p', 'c' ]
 },
 sub {
    # 1 producer
    MCE-&gt;say( &quot;producer: &quot;, MCE-&gt;wid );
 },
 sub {
    # 3 consumers
    MCE-&gt;say( &quot;consumer: &quot;, MCE-&gt;wid );
 };
 # Here, options are specified via init
 MCE::Flow-&gt;init(
    max_workers =&gt; [  1,   3  ],
    task_name   =&gt; [ 'p', 'c' ]
 );
 mce_flow \&amp;producer, \&amp;consumers;
</pre>
<dl> 
<dt>MCE::Flow-&gt;run_file ( sub { code }, file )</dt> 
 
<dt>mce_flow_f sub { code }, file</dt> 

</dl>
<p>The fastest of these is the /path/to/file. Workers communicate the next offset position among themselves with zero interaction by the manager process.</p>
<p>&quot;IO::All&quot; { File, Pipe, STDIO } is supported since MCE 1.845.</p>

<pre> # $_ contains the line when chunk_size =&gt; 1
 mce_flow_f sub { $_ }, &quot;/path/to/file&quot;;  # faster
 mce_flow_f sub { $_ }, $file_handle;
 mce_flow_f sub { $_ }, $io;              # IO::All
 mce_flow_f sub { $_ }, \$scalar;
 # chunking, any chunk_size =&gt; 1 or greater
 my %res = mce_flow_f sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    my $buf = '';
    for my $line (@{ $chunk_ref }) {
       $buf .= $line;
    }
    MCE-&gt;gather($chunk_id, $buf);
 },
 &quot;/path/to/file&quot;;
</pre>
<dl> 
<dt>MCE::Flow-&gt;run_seq ( sub { code }, $beg, $end [, $step, $fmt ] )</dt> 
 
<dt>mce_flow_s sub { code }, $beg, $end [, $step, $fmt ]</dt> 

</dl>
<p>Sequence may be defined as a list, an array reference, or a hash reference. The functions require both begin and end values to run. Step and format are optional. The format is passed to sprintf (% may be omitted below).</p>

<pre> my ($beg, $end, $step, $fmt) = (10, 20, 0.1, &quot;%4.1f&quot;);
 # $_ contains the sequence number when chunk_size =&gt; 1
 mce_flow_s sub { $_ }, $beg, $end, $step, $fmt;
 mce_flow_s sub { $_ }, [ $beg, $end, $step, $fmt ];
 mce_flow_s sub { $_ }, {
    begin =&gt; $beg, end =&gt; $end,
    step =&gt; $step, format =&gt; $fmt
 };
 # chunking, any chunk_size =&gt; 1 or greater
 my %res = mce_flow_s sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    my $buf = '';
    for my $seq (@{ $chunk_ref }) {
       $buf .= &quot;$seq\n&quot;;
    }
    MCE-&gt;gather($chunk_id, $buf);
 },
 [ $beg, $end ];
</pre>
<p>The sequence engine can compute 'begin' and 'end' items only, for the chunk, and not the items in between (hence boundaries only). This option applies to sequence only and has no effect when chunk_size equals 1.</p>
<p>The time to run is 0.006s below. This becomes 0.827s without the bounds_only option due to computing all items in between, thus creating a very large array. Basically, specify bounds_only =&gt; 1 when boundaries is all you need for looping inside the block; e.g. Monte Carlo simulations.</p>
<p>Time was measured using 1 worker to emphasize the difference.</p>

<pre> use MCE::Flow;
 MCE::Flow-&gt;init(
    max_workers =&gt; 1, chunk_size =&gt; 1_250_000,
    bounds_only =&gt; 1
 );
 # Typically, the input scalar $_ contains the sequence number
 # when chunk_size =&gt; 1, unless the bounds_only option is set
 # which is the case here. Thus, $_ points to $chunk_ref.
 mce_flow_s sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    # $chunk_ref contains 2 items, not 1_250_000
    # my ( $begin, $end ) = ( $_-&gt;[0], $_-&gt;[1] );
    my $begin = $chunk_ref-&gt;[0];
    my $end   = $chunk_ref-&gt;[1];
    # for my $seq ( $begin .. $end ) {
    #    ...
    # }
    MCE-&gt;printf(&quot;%7d .. %8d\n&quot;, $begin, $end);
 },
 [ 1, 10_000_000 ];
 -- Output
       1 ..  1250000
 1250001 ..  2500000
 2500001 ..  3750000
 3750001 ..  5000000
 5000001 ..  6250000
 6250001 ..  7500000
 7500001 ..  8750000
 8750001 .. 10000000
</pre>
<dl> 
<dt>MCE::Flow-&gt;run ( { input_data =&gt; iterator }, sub { code } )</dt> 
 
<dt>mce_flow { input_data =&gt; iterator }, sub { code }</dt> 

</dl>
<p>An iterator reference may be specified for input_data. The only other way is to specify input_data via MCE::Flow-&gt;init. This prevents MCE::Flow from configuring the iterator reference as another user task which will not work.</p>
<p>Iterators are described under section &quot;SYNTAX for INPUT_DATA&quot; at MCE::Core.</p>

<pre> MCE::Flow-&gt;init(
    input_data =&gt; iterator
 );
 mce_flow sub { $_ };
</pre> <h2>GATHERING DATA</h2>
<p>Unlike MCE::Map where gather and output order are done for you automatically, the gather method is used to have results sent back to the manager process.</p>

<pre> use MCE::Flow chunk_size =&gt; 1;
 ## Output order is not guaranteed.
 my @a1 = mce_flow sub { MCE-&gt;gather($_ * 2) }, 1..100;
 print &quot;@a1\n\n&quot;;
 ## Outputs to a hash instead (key, value).
 my %h1 = mce_flow sub { MCE-&gt;gather($_, $_ * 2) }, 1..100;
 print &quot;@h1{1..100}\n\n&quot;;
 ## This does the same thing due to chunk_id starting at one.
 my %h2 = mce_flow sub { MCE-&gt;gather(MCE-&gt;chunk_id, $_ * 2) }, 1..100;
 print &quot;@h2{1..100}\n\n&quot;;
</pre>
<p>The gather method may be called multiple times within the block unlike return which would leave the block. Therefore, think of gather as yielding results immediately to the manager process without actually leaving the block.</p>

<pre> use MCE::Flow chunk_size =&gt; 1, max_workers =&gt; 3;
 my @hosts = qw(
    hosta hostb hostc hostd hoste
 );
 my %h3 = mce_flow sub {
    my ($output, $error, $status); my $host = $_;
    ## Do something with $host;
    $output = &quot;Worker &quot;. MCE-&gt;wid .&quot;: Hello from $host&quot;;
    if (MCE-&gt;chunk_id % 3 == 0) {
       ## Simulating an error condition
       local $? = 1; $status = $?;
       $error = &quot;Error from $host&quot;
    }
    else {
       $status = 0;
    }
    ## Ensure unique keys (key, value) when gathering to
    ## a hash.
    MCE-&gt;gather(&quot;$host.out&quot;, $output);
    MCE-&gt;gather(&quot;$host.err&quot;, $error) if (defined $error);
    MCE-&gt;gather(&quot;$host.sta&quot;, $status);
 }, @hosts;
 foreach my $host (@hosts) {
    print $h3{&quot;$host.out&quot;}, &quot;\n&quot;;
    print $h3{&quot;$host.err&quot;}, &quot;\n&quot; if (exists $h3{&quot;$host.err&quot;});
    print &quot;Exit status: &quot;, $h3{&quot;$host.sta&quot;}, &quot;\n\n&quot;;
 }
 -- Output
 Worker 3: Hello from hosta
 Exit status: 0
 Worker 2: Hello from hostb
 Exit status: 0
 Worker 1: Hello from hostc
 Error from hostc
 Exit status: 1
 Worker 3: Hello from hostd
 Exit status: 0
 Worker 2: Hello from hoste
 Exit status: 0
</pre>
<p>The following uses an anonymous array containing 3 elements when gathering data. Serialization is automatic behind the scene.</p>

<pre> my %h3 = mce_flow sub {
    ...
    MCE-&gt;gather($host, [$output, $error, $status]);
 }, @hosts;
 foreach my $host (@hosts) {
    print $h3{$host}-&gt;[0], &quot;\n&quot;;
    print $h3{$host}-&gt;[1], &quot;\n&quot; if (defined $h3{$host}-&gt;[1]);
    print &quot;Exit status: &quot;, $h3{$host}-&gt;[2], &quot;\n\n&quot;;
 }
</pre>
<p>Although MCE::Map comes to mind, one may want additional control when gathering data such as retaining output order.</p>

<pre> use MCE::Flow;
 sub preserve_order {
    my %tmp; my $order_id = 1; my $gather_ref = $_[0];
    return sub {
       $tmp{ (shift) } = \@_;
       while (1) {
          last unless exists $tmp{$order_id};
          push @{ $gather_ref }, @{ delete $tmp{$order_id++} };
       }
       return;
    };
 }
 ## Workers persist for the most part after running. Though, not always
 ## the case and depends on Perl. Pass a reference to a subroutine if
 ## workers must persist; e.g. mce_flow { ... }, \&amp;foo, 1..100000.
 MCE::Flow-&gt;init(
    chunk_size =&gt; 'auto', max_workers =&gt; 'auto'
 );
 for (1..2) {
    my @m2;
    mce_flow {
       gather =&gt; preserve_order(\@m2)
    },
    sub {
       my @a; my ($mce, $chunk_ref, $chunk_id) = @_;
       ## Compute the entire chunk data at once.
       push @a, map { $_ * 2 } @{ $chunk_ref };
       ## Afterwards, invoke the gather feature, which
       ## will direct the data to the callback function.
       MCE-&gt;gather(MCE-&gt;chunk_id, @a);
    }, 1..100000;
    print scalar @m2, &quot;\n&quot;;
 }
 MCE::Flow-&gt;finish;
</pre>
<p>All 6 models support 'auto' for chunk_size unlike the Core API. Think of the models as the basis for providing JIT for MCE. They create the instance, tune max_workers, and tune chunk_size automatically regardless of the hardware.</p>
<p>The following does the same thing using the Core API. Workers persist after running.</p>

<pre> use MCE;
 sub preserve_order {
    ...
 }
 my $mce = MCE-&gt;new(
    max_workers =&gt; 'auto', chunk_size =&gt; 8000,
    user_func =&gt; sub {
       my @a; my ($mce, $chunk_ref, $chunk_id) = @_;
       ## Compute the entire chunk data at once.
       push @a, map { $_ * 2 } @{ $chunk_ref };
       ## Afterwards, invoke the gather feature, which
       ## will direct the data to the callback function.
       MCE-&gt;gather(MCE-&gt;chunk_id, @a);
    }
 );
 for (1..2) {
    my @m2;
    $mce-&gt;process({ gather =&gt; preserve_order(\@m2) }, [1..100000]);
    print scalar @m2, &quot;\n&quot;;
 }
 $mce-&gt;shutdown;
</pre> <h2>MANUAL SHUTDOWN</h2>
<dl> 
<dt>MCE::Flow-&gt;finish</dt> 
 
<dt>MCE::Flow::finish</dt> 

</dl>
<p>Workers remain persistent as much as possible after running. Shutdown occurs automatically when the script terminates. Call finish when workers are no longer needed.</p>

<pre> use MCE::Flow;
 MCE::Flow-&gt;init(
    chunk_size =&gt; 20, max_workers =&gt; 'auto'
 );
 mce_flow sub { ... }, 1..100;
 MCE::Flow-&gt;finish;
</pre> <h2>INDEX</h2>
<p>MCE, MCE::Core</p> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>
