---
title: "MCE::Candy(3)"
name: "mce-candy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-candy/"
description: "MCE::Candy – Sugar methods and output iterators"
---

<p>MCE::Candy – Sugar methods and output iterators</p> <h2>VERSION</h2>
<p>This document describes MCE::Candy version 1.902</p> <h2>DESCRIPTION</h2>
<p>This module provides a collection of sugar methods and helpful output iterators for preserving output order.</p> <h2>&quot;FOR&quot; SUGAR METHODS</h2>
<p>The sugar methods described below were created prior to the 1.5 release which added MCE Models. This module is loaded automatically upon calling a &quot;for&quot; method.</p> <h3>$mce-&gt;forchunk ( $input_data [, { options } ], sub { ... } )</h3>
<p>Forchunk, foreach, and forseq are sugar methods in MCE. Workers are spawned automatically, the code block is executed in parallel, and shutdown is called. Do not call these methods if workers must persist afterwards.</p>
<p>Specifying options is optional. Valid options are the same as for the process method.</p>

<pre> ## Declare a MCE instance.
 my $mce = MCE-&gt;new(
    max_workers =&gt; $max_workers,
    chunk_size  =&gt; 20
 );
 ## Arguments inside the code block are the same as passed to user_func.
 $mce-&gt;forchunk(\@input_array, sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    foreach ( @{ $chunk_ref } ) {
       MCE-&gt;print(&quot;$chunk_id: $_\n&quot;);
    }
 });
 ## Input hash, current API available since 1.828.
 $mce-&gt;forchunk(\%input_hash, sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    for my $key ( keys %{ $chunk_ref } ) {
       MCE-&gt;print(&quot;$chunk_id: [ $key ] &quot;, $chunk_ref-&gt;{$key}, &quot;\n&quot;);
    }
 });
 ## Passing chunk_size as an option.
 $mce-&gt;forchunk(\@input_array, { chunk_size =&gt; 30 }, sub { ... });
 $mce-&gt;forchunk(\%input_hash, { chunk_size =&gt; 30 }, sub { ... });
</pre> <h3>$mce-&gt;foreach ( $input_data [, { options } ], sub { ... } )</h3>
<p>Foreach implies chunk_size =&gt; 1 and cannot be overwritten. Thus, looping is not necessary inside the block. Unlike forchunk above, a hash reference as input data isn't allowed.</p>

<pre> my $mce = MCE-&gt;new(
    max_workers =&gt; $max_workers
 );
 $mce-&gt;foreach(\@input_data, sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    my $row = $chunk_ref-&gt;[0];
    MCE-&gt;print(&quot;$chunk_id: $row\n&quot;);
 });
</pre> <h3>$mce-&gt;forseq ( $sequence_spec [, { options } ], sub { ... } )</h3>
<p>Sequence may be defined using an array or hash reference.</p>

<pre> my $mce = MCE-&gt;new(
    max_workers =&gt; 3
 );
 $mce-&gt;forseq([ 20, 40 ], sub {
    my ($mce, $n, $chunk_id) = @_;
    my $result = `ping 192.168.1.${n}`;
    ...
 });
 $mce-&gt;forseq({ begin =&gt; 15, end =&gt; 10, step =&gt; -1 }, sub {
    my ($mce, $n, $chunk_id) = @_;
    print $n, &quot; from &quot;, MCE-&gt;wid, &quot;\n&quot;;
 });
</pre>
<p>The $n_seq variable points to an array_ref of sequences. Chunk size defaults to 1 when not specified.</p>

<pre> $mce-&gt;forseq([ 20, 80 ], { chunk_size =&gt; 10 }, sub {
    my ($mce, $n_seq, $chunk_id) = @_;
    for my $n ( @{ $n_seq } ) {
       my $result = `ping 192.168.1.${n}`;
       ...
    }
 });
</pre> <h2>OUTPUT ITERATORS WITH INPUT</h2>
<p>This module provides three output iterators useful for preserving output order while gathering data. The chunk_id value must be the first argument to gather. Gather must be called once and not more inside the block.</p> <h3>gather =&gt; MCE::Candy::out_iter_array( \@array )</h3>
<p>The example utilizes the Core API with chunking disabled. Basically, setting chunk_size to 1.</p>

<pre> use MCE;
 use MCE::Candy;
 my @results;
 my $mce = MCE-&gt;new(
    chunk_size =&gt; 1, max_workers =&gt; 4,
    gather =&gt; MCE::Candy::out_iter_array(\@results),
    user_func =&gt; sub {
       my ($mce, $chunk_ref, $chunk_id) = @_;
       $mce-&gt;gather($chunk_id, $chunk_ref-&gt;[0] * 2);
    }
 );
 $mce-&gt;process([ 100 .. 109 ]);
 $mce-&gt;shutdown();
 print &quot;@results&quot;, &quot;\n&quot;;
 -- Output
 200 202 204 206 208 210 212 214 216 218
</pre>
<p>Chunking may be desired for thousands or more items. In other words, wanting to reduce the overhead placed on IPC.</p>

<pre> use MCE;
 use MCE::Candy;
 my @results;
 my $mce = MCE-&gt;new(
    chunk_size =&gt; 100, max_workers =&gt; 4,
    gather =&gt; MCE::Candy::out_iter_array(\@results),
    user_func =&gt; sub {
       my ($mce, $chunk_ref, $chunk_id) = @_;
       my @output;
       foreach my $item (@{ $chunk_ref }) {
          push @output, $item * 2;
       }
       $mce-&gt;gather($chunk_id, @output);
    }
 );
 $mce-&gt;process([ 100_000 .. 200_000 - 1 ]);
 $mce-&gt;shutdown();
 print scalar @results, &quot;\n&quot;;
 -- Output
 100000
</pre> <h3>gather =&gt; MCE::Candy::out_iter_callback( \&amp;cb_func )</h3>
<p>MCE workers pass arguments for the callback function. The chunk_id argument to gather is used internally for calling the callback function orderly.</p>
<p>Current API available since 1.897.</p>

<pre> use MCE;
 use MCE::Candy;
 my @results;
 my $max_status = 0;
 sub upd_vars {
    push @results, @{ $_[0] };
    $max_status = $_[1] if ($_[1] &gt; $max_status);
 }
 my $mce = MCE-&gt;new(
    chunk_size =&gt; 100, max_workers =&gt; 4,
    gather =&gt; MCE::Candy::out_iter_callback(\&amp;upd_vars),
    user_func =&gt; sub {
       my ($mce, $chunk_ref, $chunk_id) = @_;
       my @output;
       foreach my $item (@{ $chunk_ref }) {
          push @output, $item * 2;
       }
       my $status = $mce-&gt;chunk_id == 3 ? 2 : 0;
       $mce-&gt;gather($chunk_id, [ @output ], $status);
    }
 );
 $mce-&gt;process([ 100_000 .. 200_000 - 1 ]);
 $mce-&gt;shutdown();
 print scalar @results, &quot;\n&quot;;
 print $max_status, &quot;\n&quot;;
 -- Output
 100000
 2
</pre> <h3>gather =&gt; MCE::Candy::out_iter_fh( $fh )</h3>
<p>Let's change things a bit and use MCE::Flow for the next 2 examples. Chunking is not desired for the first example.</p>

<pre> use MCE::Flow;
 use MCE::Candy;
 open my $fh, '&gt;', '/tmp/foo.txt';
 mce_flow {
    chunk_size =&gt; 1, max_workers =&gt; 4,
    gather =&gt; MCE::Candy::out_iter_fh($fh)
 },
 sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    $mce-&gt;gather($chunk_id, $chunk_ref-&gt;[0] * 2, &quot;\n&quot;);
 }, (100 .. 109);
 close $fh;
 -- Output sent to '/tmp/foo.txt'
 200
 202
 204
 206
 208
 210
 212
 214
 216
 218
</pre> <h3>gather =&gt; MCE::Candy::out_iter_fh( $io )</h3>
<p>Same thing, an &quot;IO::*&quot; object that can &quot;print&quot; is supported since MCE 1.845.</p>

<pre> use IO::All;
 use MCE::Flow;
 use MCE::Candy;
 my $io = io('/tmp/foo.txt');  # i.e. $io-&gt;can('print')
 mce_flow {
    chunk_size =&gt; 1, max_workers =&gt; 4,
    gather =&gt; MCE::Candy::out_iter_fh($io)
 },
 sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    $mce-&gt;gather($chunk_id, $chunk_ref-&gt;[0] * 2, &quot;\n&quot;);
 }, (100 .. 109);
 $io-&gt;close;
 -- Output sent to '/tmp/foo.txt'
 200
 202
 204
 206
 208
 210
 212
 214
 216
 218
</pre>
<p>Chunking is desired for the next example due to processing many thousands.</p>

<pre> use MCE::Flow;
 use MCE::Candy;
 open my $fh, '&gt;', '/tmp/foo.txt';
 mce_flow {
    chunk_size =&gt; 100, max_workers =&gt; 4,
    gather =&gt; MCE::Candy::out_iter_fh( $fh )
 },
 sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    my @output;
    foreach my $item (@{ $chunk_ref }) {
       push @output, ($item * 2) . &quot;\n&quot;;
    }
    $mce-&gt;gather($chunk_id, @output);
 }, (100_000 .. 200_000 - 1);
 close $fh;
 print -s '/tmp/foo.txt', &quot;\n&quot;;
 -- Output
 700000
</pre> <h2>OUTPUT ITERATORS WITHOUT INPUT</h2>
<p>Input data is not a requirement for using the output iterators. The 'chunk_id' argument to gather is still needed and set uniquely, same as 'wid' when not processing input data.</p> <h3>gather =&gt; MCE::Candy::out_iter_array( \@array )</h3> <h3>gather =&gt; MCE::Candy::out_iter_callback( \&amp;cb_func )</h3>
<pre> use MCE::Flow;
 use MCE::Candy;
 my @results;
 sub append_results {
    push @results, $_[0];
 }
 mce_flow {
    max_workers =&gt; 'auto', ## Note that 'auto' is never greater than 8
    gather =&gt; MCE::Candy::out_iter_array(\@results),
  # gather =&gt; MCE::Candy::out_iter_callback(\&amp;append_results),
 },
 sub {
    my ($mce) = @_;        ## This line is not necessary
                           ## Calling via module okay; e.g: MCE-&gt;method
    ## Do work
    ## Sending a complex data structure is allowed
    ## Output will become orderly by iterator
    $mce-&gt;gather( $mce-&gt;wid, {
       wid =&gt; $mce-&gt;wid, result =&gt; $mce-&gt;wid * 2
    });
 };
 foreach my $href (@results) {
    print $href-&gt;{wid} .&quot;: &quot;. $href-&gt;{result} .&quot;\n&quot;;
 }
 -- Output
 1: 2
 2: 4
 3: 6
 4: 8
 5: 10
 6: 12
 7: 14
 8: 16
</pre> <h3>gather =&gt; MCE::Candy::out_iter_fh( $fh )</h3>
<pre> use MCE::Flow;
 use MCE::Candy;
 open my $fh, '&gt;', '/tmp/out.txt';
 mce_flow {
    max_workers =&gt; 'auto', ## See get_ncpu in &lt;MCE::Util|MCE::Util&gt; 
    gather =&gt; MCE::Candy::out_iter_fh($fh)
 },
 sub {
    my $output = &quot;# Worker ID: &quot; . MCE-&gt;wid . &quot;\n&quot;;
    ## Append results to $output string
    $output .= (MCE-&gt;wid * 2) . &quot;\n\n&quot;;
    ## Output will become orderly by iterator
    MCE-&gt;gather( MCE-&gt;wid, $output );
 };
 close $fh;
 -- Output
 # Worker ID: 1
 2
 # Worker ID: 2
 4
 # Worker ID: 3
 6
 # Worker ID: 4
 8
 # Worker ID: 5
 10
 # Worker ID: 6
 12
 # Worker ID: 7
 14
 # Worker ID: 8
 16
</pre> <h2>INDEX</h2>
<p>MCE, MCE::Core</p> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>
