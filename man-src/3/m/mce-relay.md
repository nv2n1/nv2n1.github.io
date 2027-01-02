---
title: "MCE::Relay(3)"
name: "mce-relay"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-relay/"
description: "MCE::Relay – Extends Many-Core Engine with relay capabilities"
---

<p>MCE::Relay – Extends Many-Core Engine with relay capabilities</p> <h2>VERSION</h2>
<p>This document describes MCE::Relay version 1.902</p> <h2>SYNOPSIS</h2>
<pre><code> use MCE::Flow;
 my $file = shift || \*STDIN;
 ## Line Count #######################################
 mce_flow_f {
    max_workers =&gt; 4,
    use_slurpio =&gt; 1,
    init_relay  =&gt; 0,
 },
 sub {
    my ($mce, $slurp_ref, $chunk_id) = @_;
    my $line_count = ($$slurp_ref =~ tr/\n//);
    ## Receive and pass on updated information.
    my $lines_read = MCE::relay { $_ += $line_count };
 }, $file;
 my $total_lines = MCE-&gt;relay_final;
 print {*STDERR} "$total_lines\n";
 ## Orderly Action ###################################
 $| = 1; # Important, must flush output immediately.
 mce_flow_f {
    max_workers =&gt; 2,
    use_slurpio =&gt; 1,
    init_relay  =&gt; 0,
 },
 sub {
    my ($mce, $slurp_ref, $chunk_id) = @_;
    ## The relay value is relayed and remains 0.
    ## Writes to STDOUT orderly.
    MCE-&gt;relay_lock;
    print $$slurp_ref;
    MCE-&gt;relay_unlock;
 }, $file;</code></pre><h2>DESCRIPTION</h2>
<p>This module enables workers to receive and pass on information orderly with zero involvement by the manager process while running. The module is loaded automatically when MCE option &quot;init_relay&quot; is specified.</p>
<p>All workers (belonging to task_id 0) must participate when relaying data.</p>
<p>Relaying is not meant for passing big data. The last worker will stall if exceeding the buffer size for the socket. Not exceeding 16 KiB - 7 is safe across all platforms.</p> <h2>API DOCUMENTATION</h2>
<dl> 
<dt>MCE::relay { code }</dt> 
 
<dt>mce_relay { code } since 1.882</dt> 
 
<dt>MCE-&gt;relay ( sub { code } )</dt> 
 
<dt>$mce-&gt;relay ( sub { code } )</dt> 

</dl>
<p>Relay is enabled by defining the init_relay option which takes a hash or array reference, or a scalar value. Relaying is orderly and driven by chunk_id when processing data, otherwise task_wid. Omitting the code block (e.g. MCE::relay) relays forward.</p>
<p>Below, relaying multiple values via a HASH reference.</p>

<pre> use MCE::Flow max_workers =&gt; 4;
 mce_flow {
    init_relay =&gt; { p =&gt; 0, e =&gt; 0 },
 },
 sub {
    my $wid = MCE-&gt;wid;
    my $pass = $wid % 3;  # simulate work
    my $errs = $wid % 2;
    ## relay (include the trailing semicolon)
    my %last_rpt = MCE::relay { $_-&gt;{p} += $pass; $_-&gt;{e} += $errs };
    MCE-&gt;print(&quot;$wid: passed $pass, errors $errs\n&quot;);
    return;
 };
 my %results = MCE-&gt;relay_final;
 print &quot;   passed $results{p}, errors $results{e} final\n\n&quot;;
 -- Output
 1: passed 1, errors 1
 2: passed 2, errors 0
 3: passed 0, errors 1
 4: passed 1, errors 0
    passed 4, errors 2 final
</pre>
<p>Or multiple values via an ARRAY reference.</p>

<pre> use MCE::Flow max_workers =&gt; 4;
 mce_flow {
    init_relay =&gt; [ 0, 0 ],
 },
 sub {
    my $wid = MCE-&gt;wid;
    ## do work
    my $pass = $wid % 3;
    my $errs = $wid % 2;
    ## relay
    my @last_rpt = MCE::relay { $_-&gt;[0] += $pass; $_-&gt;[1] += $errs };
    MCE-&gt;print(&quot;$wid: passed $pass, errors $errs\n&quot;);
    return;
 };
 my ($pass, $errs) = MCE-&gt;relay_final;
 print &quot;   passed $pass, errors $errs final\n\n&quot;;
 -- Output
 1: passed 1, errors 1
 2: passed 2, errors 0
 3: passed 0, errors 1
 4: passed 1, errors 0
    passed 4, errors 2 final
</pre>
<p>Or simply a scalar value.</p>

<pre> use MCE::Flow max_workers =&gt; 4;
 mce_flow {
    init_relay =&gt; 0,
 },
 sub {
    my $wid = MCE-&gt;wid;
    ## do work
    my $bytes_read = 1000 + ((MCE-&gt;wid % 3) * 3);
    ## relay
    my $last_offset = MCE::relay { $_ += $bytes_read };
    ## output
    MCE-&gt;print(&quot;$wid: $bytes_read\n&quot;);
    return;
 };
 my $total = MCE-&gt;relay_final;
 print &quot;   $total size\n\n&quot;;
 -- Output
 1: 1003
 2: 1006
 3: 1000
 4: 1003
    4012 size
</pre>
<dl> 
<dt>MCE-&gt;relay_final ( void )</dt> 
 
<dt>$mce-&gt;relay_final ( void )</dt> 

</dl>
<p>Call this method to obtain the final relay value(s) after running. See included example findnull.pl for another use case.</p>

<pre> use MCE max_workers =&gt; 4;
 my $mce = MCE-&gt;new(
    init_relay =&gt; [ 0, 100 ],       ## initial values (two counters)
    user_func =&gt; sub {
       my ($mce) = @_;
       ## do work
       my ($acc1, $acc2) = (10, 20);
       ## relay to next worker
       MCE::relay { $_-&gt;[0] += $acc1; $_-&gt;[1] += $acc2 };
       return;
    }
 )-&gt;run;
 my ($cnt1, $cnt2) = $mce-&gt;relay_final;
 print &quot;$cnt1 : $cnt2\n&quot;;
 -- Output
 40 : 180
</pre>
<dl> 
<dt>MCE-&gt;relay_recv ( void )</dt> 
 
<dt>$mce-&gt;relay_recv ( void )</dt> 

</dl>
<p>Call this method to obtain the next relay value before relaying. This allows serial-code to be processed orderly between workers. The following is a parallel demonstration for the fasta-benchmark on the web.</p>

<pre> # perl fasta.pl 25000000
 # The Computer Language Benchmarks game
 # https://benchmarksgame-team.pages.debian.net/benchmarksgame/
 #
 # contributed by Barry Walsh
 # port of fasta.rb #6
 #
 # MCE::Flow version by Mario Roy
 # requires MCE 1.807+
 # requires MCE::Shared 1.806+
 use strict;
 use warnings;
 use feature 'say';
 use MCE::Flow;
 use MCE::Shared;
 use MCE::Candy;
 use constant IM =&gt; 139968;
 use constant IA =&gt; 3877;
 use constant IC =&gt; 29573;
 my $LAST = MCE::Shared-&gt;scalar( 42 );
 my $alu =
    'GGCCGGGCGCGGTGGCTCACGCCTGTAATCCCAGCACTTTGG' .
    'GAGGCCGAGGCGGGCGGATCACCTGAGGTCAGGAGTTCGAGA' .
    'CCAGCCTGGCCAACATGGTGAAACCCCGTCTCTACTAAAAAT' .
    'ACAAAAATTAGCCGGGCGTGGTGGCGCGCGCCTGTAATCCCA' .
    'GCTACTCGGGAGGCTGAGGCAGGAGAATCGCTTGAACCCGGG' .
    'AGGCGGAGGTTGCAGTGAGCCGAGATCGCGCCACTGCACTCC' .
    'AGCCTGGGCGACAGAGCGAGACTCCGTCTCAAAAA';
 my $iub = [
    [ 'a', 0.27 ], [ 'c', 0.12 ], [ 'g', 0.12 ],
    [ 't', 0.27 ], [ 'B', 0.02 ], [ 'D', 0.02 ],
    [ 'H', 0.02 ], [ 'K', 0.02 ], [ 'M', 0.02 ],
    [ 'N', 0.02 ], [ 'R', 0.02 ], [ 'S', 0.02 ],
    [ 'V', 0.02 ], [ 'W', 0.02 ], [ 'Y', 0.02 ]
 ];
 my $homosapiens = [
    [ 'a', 0.3029549426680 ],
    [ 'c', 0.1979883004921 ],
    [ 'g', 0.1975473066391 ],
    [ 't', 0.3015094502008 ]
 ];
 sub make_repeat_fasta {
    my ( $src, $n ) = @_;
    my $width = qr/(.{1,60})/;
    my $l     = length $src;
    my $s     = $src x ( ($n / $l) + 1 );
    substr( $s, $n, $l ) = '';
    while ( $s =~ m/$width/g ) { say $1 }
 }
 sub make_random_fasta {
    my ( $table, $n ) = @_;
    my $rand   = undef;
    my $width  = 60;
    my $prob   = 0.0;
    my $output = '';
    my ( $c1, $c2, $last );
    $_-&gt;[1] = ( $prob += $_-&gt;[1] ) for @$table;
    $c1  = '$rand = ( $last = ( $last * IA + IC ) % IM ) / IM;';
    $c1 .= &quot;\$output .= '$_-&gt;[0]', next if $_-&gt;[1] &gt; \$rand;\n&quot; for @$table;
    my $seq = MCE::Shared-&gt;sequence(
       { chunk_size =&gt; 2000, bounds_only =&gt; 1 },
       1, $n / $width
    );
    my $code1 = q{
       while ( 1 ) {
          # --------------------------------------------
          # Process code orderly between workers.
          # --------------------------------------------
          my $chunk_id = MCE-&gt;relay_recv;
          my ( $begin, $end ) = $seq-&gt;next;
          MCE-&gt;relay, last if ( !defined $begin );
          my $last = $LAST-&gt;get;
          my $temp = $last;
          # Pre-compute $LAST value for the next worker
          for ( 1 .. ( $end - $begin + 1 ) * $width ) {
             $temp = ( $temp * IA + IC ) % IM;
          }
          $LAST-&gt;set( $temp );
          # Increment chunk_id value
          MCE-&gt;relay( sub { $_ += 1 } );
          # --------------------------------------------
          # Also run code in parallel between workers.
          # --------------------------------------------
          for ( $begin .. $end ) {
             for ( 1 .. $width ) { !C! }
             $output .= &quot;\n&quot;;
          }
          # --------------------------------------------
          # Display orderly.
          # --------------------------------------------
          MCE-&gt;gather( $chunk_id, $output );
          $output = '';
       }
    };
    $code1 =~ s/!C!/$c1/g;
    MCE::Flow-&gt;init(
       max_workers =&gt; 4, ## MCE::Util-&gt;get_ncpu || 4,
       gather      =&gt; MCE::Candy::out_iter_fh( \*STDOUT ),
       init_relay  =&gt; 1,
       use_threads =&gt; 0,
    );
    MCE::Flow-&gt;run( sub { eval $code1 } );
    MCE::Flow-&gt;finish;
    $last = $LAST-&gt;get;
    $c2  = '$rand = ( $last = ( $last * IA + IC ) % IM ) / IM;';
    $c2 .= &quot;print('$_-&gt;[0]'), next if $_-&gt;[1] &gt; \$rand;\n&quot; for @$table;
    my $code2 = q{
       if ( $n % $width != 0 ) {
          for ( 1 .. $n % $width ) { !C! }
          print &quot;\n&quot;;
       }
    };
    $code2 =~ s/!C!/$c2/g;
    eval $code2;
    $LAST-&gt;set( $last );
 }
 my $n = $ARGV[0] || 27;
 say &quot;&gt;ONE Homo sapiens alu&quot;;
 make_repeat_fasta( $alu, $n * 2 );
 say &quot;&gt;TWO IUB ambiguity codes&quot;;
 make_random_fasta( $iub, $n * 3 );
 say &quot;&gt;THREE Homo sapiens frequency&quot;;
 make_random_fasta( $homosapiens, $n * 5 );
</pre>
<dl> 
<dt>MCE-&gt;relay_lock ( void )</dt> 
 
<dt>MCE-&gt;relay_unlock ( void )</dt> 
 
<dt>$mce-&gt;relay_lock ( void )</dt> 
 
<dt>$mce-&gt;relay_unlock ( void )</dt> 

</dl>
<p>The &quot;relay_lock&quot; and &quot;relay_unlock&quot; methods, added to MCE 1.807, are aliases for &quot;relay_recv&quot; and &quot;relay&quot; respectively. Together, they allow one to perform an exclusive action prior to actual relaying of data.</p>
<p>Relaying is driven by &quot;chunk_id&quot; or &quot;task_wid&quot; when not processing input, as seen here.</p>

<pre> MCE-&gt;new(
    max_workers =&gt; 8,
    init_relay =&gt; 0,
    user_func =&gt; sub {
       MCE-&gt;relay_lock;
       MCE-&gt;say(&quot;wid: &quot;, MCE-&gt;task_wid);
       MCE-&gt;relay_unlock( sub {
          $_ += 2;
       });
    }
 )-&gt;run;
 MCE-&gt;say(&quot;sum: &quot;, MCE-&gt;relay_final);
 __END__
 wid: 1
 wid: 2
 wid: 3
 wid: 4
 wid: 5
 wid: 6
 wid: 7
 wid: 8
 sum: 16
</pre>
<p>Described above, &quot;relay&quot; takes a code block and combines &quot;relay_lock&quot; and &quot;relay_unlock&quot; into a single call. To make this more interesting, I define &quot;init_relay&quot; to a hash containing two key-value pairs.</p>

<pre> MCE-&gt;new(
    max_workers =&gt; 8,
    init_relay =&gt; { count =&gt; 0, total =&gt; 0 },
    user_func =&gt; sub {
       MCE-&gt;relay_lock;
       MCE-&gt;say(&quot;wid: &quot;, MCE-&gt;task_wid);
       MCE-&gt;relay_unlock( sub {
          $_-&gt;{count} += 1;
          $_-&gt;{total} += 2;
       });
    }
 )-&gt;run;
 my %results = MCE-&gt;relay_final;
 MCE-&gt;say(&quot;count: &quot;, $results{count});
 MCE-&gt;say(&quot;total: &quot;, $results{total});
 __END__
 wid: 1
 wid: 2
 wid: 3
 wid: 4
 wid: 5
 wid: 6
 wid: 7
 wid: 8
 count: 8
 total: 16
</pre>
<p>Below, &quot;user_func&quot; is taken from the &quot;cat.pl&quot; MCE example. Incrementing the count is done only when the &quot;-n&quot; switch is passed to the script. Otherwise, output is displaced orderly and not necessary to update the $_ value if exclusive locking is all you need.</p>

<pre> user_func =&gt; sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    if ($n_flag) {
       ## Relays the total lines read.
       my $output = ''; my $line_count = ($$chunk_ref =~ tr/\n//);
       my $lines_read = MCE::relay { $_ += $line_count };
       open my $fh, '&lt;', $chunk_ref;
       $output .= sprintf &quot;%6d\t%s&quot;, ++$lines_read, $_ while (&lt;$fh&gt;);
       close $fh;
       $output .= &quot;:$chunk_id&quot;;
       MCE-&gt;do('display_chunk', $output);
    }
    else {
       ## The following is another way to have ordered output. Workers
       ## write directly to STDOUT exclusively without any involvement
       ## from the manager process. The statement(s) between relay_lock
       ## and relay_unlock run serially and most important orderly.
       MCE-&gt;relay_lock;      # alias for MCE-&gt;relay_recv
       print $$chunk_ref;    # ensure $| = 1 in script
       MCE-&gt;relay_unlock;    # alias for MCE-&gt;relay
    }
    return;
 }
</pre>
<p>The following is a variant of the fasta-benchmark demonstration shown above. Here, workers write exclusively and orderly to &quot;STDOUT&quot;.</p>

<pre> # perl fasta.pl 25000000
 # The Computer Language Benchmarks game
 # https://benchmarksgame-team.pages.debian.net/benchmarksgame/
 #
 # contributed by Barry Walsh
 # port of fasta.rb #6
 #
 # MCE::Flow version by Mario Roy
 # requires MCE 1.807+
 # requires MCE::Shared 1.806+
 use strict;
 use warnings;
 use feature 'say';
 use MCE::Flow;
 use MCE::Shared;
 use constant IM =&gt; 139968;
 use constant IA =&gt; 3877;
 use constant IC =&gt; 29573;
 my $LAST = MCE::Shared-&gt;scalar( 42 );
 my $alu =
    'GGCCGGGCGCGGTGGCTCACGCCTGTAATCCCAGCACTTTGG' .
    'GAGGCCGAGGCGGGCGGATCACCTGAGGTCAGGAGTTCGAGA' .
    'CCAGCCTGGCCAACATGGTGAAACCCCGTCTCTACTAAAAAT' .
    'ACAAAAATTAGCCGGGCGTGGTGGCGCGCGCCTGTAATCCCA' .
    'GCTACTCGGGAGGCTGAGGCAGGAGAATCGCTTGAACCCGGG' .
    'AGGCGGAGGTTGCAGTGAGCCGAGATCGCGCCACTGCACTCC' .
    'AGCCTGGGCGACAGAGCGAGACTCCGTCTCAAAAA';
 my $iub = [
    [ 'a', 0.27 ], [ 'c', 0.12 ], [ 'g', 0.12 ],
    [ 't', 0.27 ], [ 'B', 0.02 ], [ 'D', 0.02 ],
    [ 'H', 0.02 ], [ 'K', 0.02 ], [ 'M', 0.02 ],
    [ 'N', 0.02 ], [ 'R', 0.02 ], [ 'S', 0.02 ],
    [ 'V', 0.02 ], [ 'W', 0.02 ], [ 'Y', 0.02 ]
 ];
 my $homosapiens = [
    [ 'a', 0.3029549426680 ],
    [ 'c', 0.1979883004921 ],
    [ 'g', 0.1975473066391 ],
    [ 't', 0.3015094502008 ]
 ];
 sub make_repeat_fasta {
    my ( $src, $n ) = @_;
    my $width = qr/(.{1,60})/;
    my $l     = length $src;
    my $s     = $src x ( ($n / $l) + 1 );
    substr( $s, $n, $l ) = '';
    while ( $s =~ m/$width/g ) { say $1 }
 }
 sub make_random_fasta {
    my ( $table, $n ) = @_;
    my $rand   = undef;
    my $width  = 60;
    my $prob   = 0.0;
    my $output = '';
    my ( $c1, $c2, $last );
    $_-&gt;[1] = ( $prob += $_-&gt;[1] ) for @$table;
    $c1  = '$rand = ( $last = ( $last * IA + IC ) % IM ) / IM;';
    $c1 .= &quot;\$output .= '$_-&gt;[0]', next if $_-&gt;[1] &gt; \$rand;\n&quot; for @$table;
    my $seq = MCE::Shared-&gt;sequence(
       { chunk_size =&gt; 2000, bounds_only =&gt; 1 },
       1, $n / $width
    );
    my $code1 = q{
       $| = 1; # Important, must flush output immediately.
       while ( 1 ) {
          # --------------------------------------------
          # Process code orderly between workers.
          # --------------------------------------------
          MCE-&gt;relay_lock;
          my ( $begin, $end ) = $seq-&gt;next;
          print( $output ), $output = '' if ( length $output );
          MCE-&gt;relay_unlock, last if ( !defined $begin );
          my $last = $LAST-&gt;get;
          my $temp = $last;
          # Pre-compute $LAST value for the next worker
          for ( 1 .. ( $end - $begin + 1 ) * $width ) {
             $temp = ( $temp * IA + IC ) % IM;
          }
          $LAST-&gt;set( $temp );
          MCE-&gt;relay_unlock;
          # --------------------------------------------
          # Also run code in parallel.
          # --------------------------------------------
          for ( $begin .. $end ) {
             for ( 1 .. $width ) { !C! }
             $output .= &quot;\n&quot;;
          }
       }
    };
    $code1 =~ s/!C!/$c1/g;
    MCE::Flow-&gt;init(
       max_workers =&gt; 4, ## MCE::Util-&gt;get_ncpu || 4,
       init_relay  =&gt; 0,
       use_threads =&gt; 0,
    );
    MCE::Flow-&gt;run( sub { eval $code1 } );
    MCE::Flow-&gt;finish;
    $last = $LAST-&gt;get;
    $c2  = '$rand = ( $last = ( $last * IA + IC ) % IM ) / IM;';
    $c2 .= &quot;print('$_-&gt;[0]'), next if $_-&gt;[1] &gt; \$rand;\n&quot; for @$table;
    my $code2 = q{
       if ( $n % $width != 0 ) {
          for ( 1 .. $n % $width ) { !C! }
          print &quot;\n&quot;;
       }
    };
    $code2 =~ s/!C!/$c2/g;
    eval $code2;
    $LAST-&gt;set( $last );
 }
 my $n = $ARGV[0] || 27;
 say &quot;&gt;ONE Homo sapiens alu&quot;;
 make_repeat_fasta( $alu, $n * 2 );
 say &quot;&gt;TWO IUB ambiguity codes&quot;;
 make_random_fasta( $iub, $n * 3 );
 say &quot;&gt;THREE Homo sapiens frequency&quot;;
 make_random_fasta( $homosapiens, $n * 5 );
</pre> <h2>GATHER AND RELAY DEMONSTRATIONS</h2>
<p>I received a request from John Martel to process a large flat file and expand each record to many records based on splitting out items in field 4 delimited by semicolons. Each row in the output is given a unique ID starting with one while preserving output order.</p>
<dl> 
<dt>Input File, possibly larger than 500 GiB in size</dt> 
<dd> <pre> foo|field2|field3|item1;item2;item3;item4;itemN|field5|field6|field7
 bar|field2|field3|item1;item2;item3;item4;itemN|field5|field6|field7
 baz|field2|field3|item1;item2;item3;item4;itemN|field5|field6|field7
 ...
    </pre> </dd> 
<dt>Output File</dt> 
<dd> <pre> 000000000000001|item1|foo|field2|field3|field5|field6|field7
 000000000000002|item2|foo|field2|field3|field5|field6|field7
 000000000000003|item3|foo|field2|field3|field5|field6|field7
 000000000000004|item4|foo|field2|field3|field5|field6|field7
 000000000000005|itemN|foo|field2|field3|field5|field6|field7
 000000000000006|item1|bar|field2|field3|field5|field6|field7
 000000000000007|item2|bar|field2|field3|field5|field6|field7
 000000000000008|item3|bar|field2|field3|field5|field6|field7
 000000000000009|item4|bar|field2|field3|field5|field6|field7
 000000000000010|itemN|bar|field2|field3|field5|field6|field7
 000000000000011|item1|baz|field2|field3|field5|field6|field7
 000000000000012|item2|baz|field2|field3|field5|field6|field7
 000000000000013|item3|baz|field2|field3|field5|field6|field7
 000000000000014|item4|baz|field2|field3|field5|field6|field7
 000000000000015|itemN|baz|field2|field3|field5|field6|field7
 ...
    </pre> </dd> 
<dt>Example One</dt> 

</dl>
<p>This example configures a custom function for preserving output order. Unfortunately, the sprintf function alone involves extra CPU time causing the manager process to fall behind. Thus, workers may idle while waiting for the manager process to respond to the gather request.</p>

<pre> use strict;
 use warnings;
 use MCE::Loop;
 my $infile  = shift or die &quot;Usage: $0 infile\n&quot;;
 my $newfile = 'output.dat';
 open my $fh_out, '&gt;', $newfile or die &quot;open error $newfile: $!\n&quot;;
 sub preserve_order {
     my ($fh) = @_;
     my ($order_id, $start_idx, $idx, %tmp) = (1, 1);
     return sub {
         my ($chunk_id, $aref) = @_;
         $tmp{ $chunk_id } = $aref;
         while ( my $aref = delete $tmp{ $order_id } ) {
             foreach my $line ( @{ $aref } ) {
                 $idx = sprintf &quot;%015d&quot;, $start_idx++;
                 print $fh $idx, $line;
             }
             $order_id++;
         }
     }
 }
 MCE::Loop-&gt;init(
     chunk_size =&gt; 'auto', max_workers =&gt; 3,
     gather =&gt; preserve_order($fh_out)
 );
 mce_loop_f {
     my ($mce, $chunk_ref, $chunk_id) = @_;
     my @buf;
     foreach my $line (@{ $chunk_ref }) {
         $line =~ s/\r//g; chomp $line;
         my ($f1,$f2,$f3,$items,$f5,$f6,$f7) = split /\|/, $line;
         my @items_array = split /;/, $items;
         foreach my $item (@items_array) {
             push @buf, &quot;|$item|$f1|$f2|$f3|$f5|$f6|$f7\n&quot;;
         }
     }
     MCE-&gt;gather($chunk_id, \@buf);
 } $infile;
 MCE::Loop-&gt;finish();
 close $fh_out;
</pre>
<dl> 
<dt>Example Two</dt> 

</dl>
<p>In this example, workers obtain the current ID value and increment/relay for the next worker, ordered by chunk ID behind the scene. Workers call sprintf in parallel, allowing the manager process (out_iter_fh) to accommodate up to 32 workers and not fall behind.</p>
<p>Relay accounts for the worker handling the next chunk_id value. Therefore, do not call relay more than once per chunk. Doing so will cause IPC to stall.</p>

<pre> use strict;
 use warnings;
 use MCE::Loop;
 use MCE::Candy;
 my $infile  = shift or die &quot;Usage: $0 infile\n&quot;;
 my $newfile = 'output.dat';
 open my $fh_out, '&gt;', $newfile or die &quot;open error $newfile: $!\n&quot;;
 MCE::Loop-&gt;init(
     chunk_size =&gt; 'auto', max_workers =&gt; 8,
     gather =&gt; MCE::Candy::out_iter_fh($fh_out),
     init_relay =&gt; 1
 );
 mce_loop_f {
     my ($mce, $chunk_ref, $chunk_id) = @_;
     my @lines;
     foreach my $line (@{ $chunk_ref }) {
         $line =~ s/\r//g; chomp $line;
         my ($f1,$f2,$f3,$items,$f5,$f6,$f7) = split /\|/, $line;
         my @items_array = split /;/, $items;
         foreach my $item (@items_array) {
             push @lines, &quot;$item|$f1|$f2|$f3|$f5|$f6|$f7\n&quot;;
         }
     }
     my $idx = MCE::relay { $_ += scalar @lines };
     my $buf = '';
     foreach my $line ( @lines ) {
         $buf .= sprintf &quot;%015d|%s&quot;, $idx++, $line
     }
     MCE-&gt;gather($chunk_id, $buf);
 } $infile;
 MCE::Loop-&gt;finish();
 close $fh_out;
</pre> <h2>INDEX</h2>
<p>MCE, MCE::Core</p> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>
