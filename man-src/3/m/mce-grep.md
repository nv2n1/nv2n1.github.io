---
title: "MCE::Grep(3)"
name: "mce-grep"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-grep/"
description: "MCE::Grep – Parallel grep model similar to the native grep function"
---

<p>MCE::Grep – Parallel grep model similar to the native grep function</p> <h2>VERSION</h2>
<p>This document describes MCE::Grep version 1.902</p> <h2>SYNOPSIS</h2>
<pre><code> ## Exports mce_grep, mce_grep_f, and mce_grep_s
 use MCE::Grep;
 ## Array or array_ref
 my @a = mce_grep { $_ % 5 == 0 } 1..10000;
 my @b = mce_grep { $_ % 5 == 0 } \@list;
 ## Important; pass an array_ref for deeply input data
 my @c = mce_grep { $_-&gt;[1] % 2 == 0 } [ [ 0, 1 ], [ 0, 2 ], ... ];
 my @d = mce_grep { $_-&gt;[1] % 2 == 0 } \@deeply_list;
 ## File path, glob ref, IO::All::{ File, Pipe, STDIO } obj, or scalar ref
 ## Workers read directly and not involve the manager process
 my @e = mce_grep_f { /pattern/ } "/path/to/file"; # efficient
 ## Involves the manager process, therefore slower
 my @f = mce_grep_f { /pattern/ } $file_handle;
 my @g = mce_grep_f { /pattern/ } $io;
 my @h = mce_grep_f { /pattern/ } \$scalar;
 ## Sequence of numbers (begin, end [, step, format])
 my @i = mce_grep_s { %_ * 3 == 0 } 1, 10000, 5;
 my @j = mce_grep_s { %_ * 3 == 0 } [ 1, 10000, 5 ];
 my @k = mce_grep_s { %_ * 3 == 0 } {
    begin =&gt; 1, end =&gt; 10000, step =&gt; 5, format =&gt; undef
 };</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a parallel grep implementation via Many-Core Engine. MCE incurs a small overhead due to passing of data. A fast code block will run faster natively. However, the overhead will likely diminish as the complexity increases for the code.</p>

<pre> my @m1 =     grep { $_ % 5 == 0 } 1..1000000;          ## 0.065 secs
 my @m2 = mce_grep { $_ % 5 == 0 } 1..1000000;          ## 0.194 secs
</pre>
<p>Chunking, enabled by default, greatly reduces the overhead behind the scene. The time for mce_grep below also includes the time for data exchanges between the manager and worker processes. More parallelization will be seen when the code incurs additional CPU time.</p>

<pre> my @m1 =     grep { /[2357][1468][9]/ } 1..1000000;    ## 0.353 secs
 my @m2 = mce_grep { /[2357][1468][9]/ } 1..1000000;    ## 0.218 secs
</pre>
<p>Even faster is mce_grep_s; useful when input data is a range of numbers. Workers generate sequences mathematically among themselves without any interaction from the manager process. Two arguments are required for mce_grep_s (begin, end). Step defaults to 1 if begin is smaller than end, otherwise -1.</p>

<pre> my @m3 = mce_grep_s { /[2357][1468][9]/ } 1, 1000000;  ## 0.165 secs
</pre>
<p>Although this document is about MCE::Grep, the MCE::Stream module can write results immediately without waiting for all chunks to complete. This is made possible by passing the reference to an array (in this case @m4 and @m5).</p>

<pre> use MCE::Stream default_mode =&gt; 'grep';
 my @m4; mce_stream \@m4, sub { /[2357][1468][9]/ }, 1..1000000;
    ## Completed in 0.203 secs. This is amazing considering the
    ## overhead for passing data between the manager and workers.
 my @m5; mce_stream_s \@m5, sub { /[2357][1468][9]/ }, 1, 1000000;
    ## Completed in 0.120 secs. Like with mce_grep_s, specifying a
    ## sequence specification turns out to be faster due to lesser
    ## overhead for the manager process.
</pre>
<p>A common scenario is grepping for pattern(s) inside a massive log file. Notice how parallelism increases as complexity increases for the pattern. Testing was done against a 300 MB file containing 250k lines.</p>

<pre> use MCE::Grep;
 my @m; open my $LOG, &quot;&lt;&quot;, &quot;/path/to/log/file&quot; or die &quot;$!\n&quot;;
 @m = grep { /pattern/ } &lt;$LOG&gt;;                      ##  0.756 secs
 @m = grep { /foobar|[2357][1468][9]/ } &lt;$LOG&gt;;       ## 24.681 secs
 ## Parallelism with mce_grep. This involves the manager process
 ## due to processing a file handle.
 @m = mce_grep { /pattern/ } &lt;$LOG&gt;;                  ##  0.997 secs
 @m = mce_grep { /foobar|[2357][1468][9]/ } &lt;$LOG&gt;;   ##  7.439 secs
 ## Even faster with mce_grep_f. Workers access the file directly
 ## with zero interaction from the manager process.
 my $LOG = &quot;/path/to/file&quot;;
 @m = mce_grep_f { /pattern/ } $LOG;                  ##  0.112 secs
 @m = mce_grep_f { /foobar|[2357][1468][9]/ } $LOG;   ##  6.840 secs
</pre> <h2>PARSING HUGE FILES</h2>
<p>The MCE::Grep module lacks an optimization for quickly determining if a match is found from not knowing the pattern inside the code block. Use the following snippet as a template to achieve better performance. Also, take a look at examples/egrep.pl, included with the distribution.</p>

<pre> use MCE::Loop;
 MCE::Loop-&gt;init(
    max_workers =&gt; 8, use_slurpio =&gt; 1
 );
 my $pattern  = 'karl';
 my $hugefile = 'very_huge.file';
 my @result = mce_loop_f {
    my ($mce, $slurp_ref, $chunk_id) = @_;
    ## Quickly determine if a match is found.
    ## Process slurped chunk only if true.
    if ($$slurp_ref =~ /$pattern/m) {
       my @matches;
       ## The following is fast on Unix. Performance degrades
       ## drastically on Windows beyond 4 workers.
       open my $MEM_FH, '&lt;', $slurp_ref;
       binmode $MEM_FH, ':raw';
       while (&lt;$MEM_FH&gt;) { push @matches, $_ if (/$pattern/); }
       close   $MEM_FH;
       ## Therefore, use the following construct on Windows.
       while ( $$slurp_ref =~ /([^\n]+\n)/mg ) {
          my $line = $1; # save $1 to not lose the value
          push @matches, $line if ($line =~ /$pattern/);
       }
       ## Gather matched lines.
       MCE-&gt;gather(@matches);
    }
 } $hugefile;
 print join('', @result);
</pre> <h2>OVERRIDING DEFAULTS</h2>
<p>The following list options which may be overridden when loading the module.</p>

<pre> use Sereal qw( encode_sereal decode_sereal );
 use CBOR::XS qw( encode_cbor decode_cbor );
 use JSON::XS qw( encode_json decode_json );
 use MCE::Grep
     max_workers =&gt; 4,                # Default 'auto'
     chunk_size =&gt; 100,               # Default 'auto'
     tmp_dir =&gt; &quot;/path/to/app/tmp&quot;,   # $MCE::Signal::tmp_dir
     freeze =&gt; \&amp;encode_sereal,       # \&amp;Storable::freeze
     thaw =&gt; \&amp;decode_sereal,         # \&amp;Storable::thaw
     init_relay =&gt; 0,                 # Default undef; MCE 1.882+
     use_threads =&gt; 0,                # Default undef; MCE 1.882+
 ;
</pre>
<p>From MCE 1.8 onwards, Sereal 3.015+ is loaded automatically if available. Specify &quot;Sereal =&gt; 0&quot; to use Storable instead.</p>

<pre> use MCE::Grep Sereal =&gt; 0;
</pre> <h2>CUSTOMIZING MCE</h2>
<dl> 
<dt>MCE::Grep-&gt;init ( options )</dt> 
 
<dt>MCE::Grep::init { options }</dt> 

</dl>
<p>The init function accepts a hash of MCE options. The gather option, if specified, is ignored due to being used internally by the module.</p>
<p>In scalar context (API available since 1.897), call &quot;MCE::Grep-&quot;finish&gt; automatically upon leaving the scope or program.</p>

<pre> use MCE::Grep;
 my $guard = MCE::Grep-&gt;init(
    chunk_size =&gt; 1, max_workers =&gt; 4,
    user_begin =&gt; sub {
       print &quot;## &quot;, MCE-&gt;wid, &quot; started\n&quot;;
    },
    user_end =&gt; sub {
       print &quot;## &quot;, MCE-&gt;wid, &quot; completed\n&quot;;
    }
 );
 my @a = mce_grep { $_ % 5 == 0 } 1..100;
 print &quot;\n&quot;, &quot;@a&quot;, &quot;\n&quot;;
 -- Output
 ## 2 started
 ## 3 started
 ## 1 started
 ## 4 started
 ## 3 completed
 ## 4 completed
 ## 1 completed
 ## 2 completed
 5 10 15 20 25 30 35 40 45 50 55 60 65 70 75 80 85 90 95 100
</pre> <h2>API DOCUMENTATION</h2>
<dl> 
<dt>MCE::Grep-&gt;run ( sub { code }, list )</dt> 
 
<dt>mce_grep { code } list</dt> 

</dl>
<p>Input data may be defined using a list or an array reference. Unlike MCE::Loop, Flow, and Step, specifying a hash reference as input data isn't allowed.</p>

<pre> ## Array or array_ref
 my @a = mce_grep { /[2357]/ } 1..1000;
 my @b = mce_grep { /[2357]/ } \@list;
 ## Important; pass an array_ref for deeply input data
 my @c = mce_grep { $_-&gt;[1] =~ /[2357]/ } [ [ 0, 1 ], [ 0, 2 ], ... ];
 my @d = mce_grep { $_-&gt;[1] =~ /[2357]/ } \@deeply_list;
 ## Not supported
 my @z = mce_grep { ... } \%hash;
</pre>
<dl> 
<dt>MCE::Grep-&gt;run_file ( sub { code }, file )</dt> 
 
<dt>mce_grep_f { code } file</dt> 

</dl>
<p>The fastest of these is the /path/to/file. Workers communicate the next offset position among themselves with zero interaction by the manager process.</p>
<p>&quot;IO::All&quot; { File, Pipe, STDIO } is supported since MCE 1.845.</p>

<pre> my @c = mce_grep_f { /pattern/ } &quot;/path/to/file&quot;;  # faster
 my @d = mce_grep_f { /pattern/ } $file_handle;
 my @e = mce_grep_f { /pattern/ } $io;              # IO::All
 my @f = mce_grep_f { /pattern/ } \$scalar;
</pre>
<dl> 
<dt>MCE::Grep-&gt;run_seq ( sub { code }, $beg, $end [, $step, $fmt ] )</dt> 
 
<dt>mce_grep_s { code } $beg, $end [, $step, $fmt ]</dt> 

</dl>
<p>Sequence may be defined as a list, an array reference, or a hash reference. The functions require both begin and end values to run. Step and format are optional. The format is passed to sprintf (% may be omitted below).</p>

<pre> my ($beg, $end, $step, $fmt) = (10, 20, 0.1, &quot;%4.1f&quot;);
 my @f = mce_grep_s { /[1234]\.[5678]/ } $beg, $end, $step, $fmt;
 my @g = mce_grep_s { /[1234]\.[5678]/ } [ $beg, $end, $step, $fmt ];
 my @h = mce_grep_s { /[1234]\.[5678]/ } {
    begin =&gt; $beg, end =&gt; $end,
    step =&gt; $step, format =&gt; $fmt
 };
</pre>
<dl> 
<dt>MCE::Grep-&gt;run ( sub { code }, iterator )</dt> 
 
<dt>mce_grep { code } iterator</dt> 

</dl>
<p>An iterator reference may be specified for input_data. Iterators are described under section &quot;SYNTAX for INPUT_DATA&quot; at MCE::Core.</p>

<pre> my @a = mce_grep { $_ % 3 == 0 } make_iterator(10, 30, 2);
</pre> <h2>MANUAL SHUTDOWN</h2>
<dl> 
<dt>MCE::Grep-&gt;finish</dt> 
 
<dt>MCE::Grep::finish</dt> 

</dl>
<p>Workers remain persistent as much as possible after running. Shutdown occurs automatically when the script terminates. Call finish when workers are no longer needed.</p>

<pre> use MCE::Grep;
 MCE::Grep-&gt;init(
    chunk_size =&gt; 20, max_workers =&gt; 'auto'
 );
 my @a = mce_grep { ... } 1..100;
 MCE::Grep-&gt;finish;
</pre> <h2>INDEX</h2>
<p>MCE, MCE::Core</p> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>
