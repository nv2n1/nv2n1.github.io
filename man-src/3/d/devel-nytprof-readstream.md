---
title: "Devel::NYTProf::ReadStream(3)"
name: "devel-nytprof-readstream"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-nytprof-readstream/"
description: "Devel::NYTProf::ReadStream – Read Devel::NYTProf data file as a stream"
---

<p>Devel::NYTProf::ReadStream – Read Devel::NYTProf data file as a stream</p> <h2>SYNOPSIS</h2>
<pre><code>  use Devel::NYTProf::ReadStream qw(for_chunks);
  for_chunks {
      my $tag = shift;
      print "$tag\n";
      # examine @_
      ....
  }
  # quickly dump content of a file
  use Data::Dump;
  for_chunks(\&amp;dd);</code></pre><h2>DESCRIPTION</h2>
<p>This module provide a low level interface for reading the contents of <i>nytprof.out</i> files (Devel::NYTProf data files) as a stream of chunks.</p>
<p>Currently the module only provide a single function:</p>
<dl> 
<dt>for_chunks( \&amp;callback, %opts )</dt> 
<dd>This function will read the <i>nytprof.out</i> file and invoke the given callback function for each chunk in the file. <p>The first argument passed to the callback is the chunk tag. The rest of the arguments passed depend on the tag. See &quot;Chunks&quot; for the details. The return value of the callback function is ignored.</p> <p>The <b>for_chunks()</b> function will croak if the file can't be opened or if the file format isn't recognized. The global $. variable is made to track the chunk sequence numbers and can be inspected in the callback.</p> <p>The behaviour of the function can be modified by passing key/value pairs after the callback. The contents of %opts are passed to &quot;new&quot; in Devel::NYTProf::Data.</p> <p>The function is prototyped as &quot;(&amp;%)&quot; which means that it can be invoked with a bare block representing the callback function. In that case there should be no comma before any options. Example:</p>  <pre>  for_chunk { say $_[0] } filename =&gt; &quot;myprof.out&quot;;
    </pre> </dd>
</dl> <h3>Chunks</h3>
<p>The <i>nytprof.out</i> file contains a sequence of tagged chunks that are streamed out as the profiled program runs. This documents how the chunks appear when presented to the callback function of the <b>for_chunks()</b> function for version 4.0 of the file format.</p>
<p><i>Note that the chunks and their arguments are liable to change</i> <i>between versions as NYTProf evolves.</i></p>
<dl> 
<dt>VERSION =&gt; $major, $minor</dt> 
<dd>The first chunk in the file declare what version of the file format was used for the current file.</dd> 
<dt>COMMENT =&gt; $text</dt> 
<dd>This chunk is just some textual content that can be ignored.</dd> 
<dt>ATTRIBUTE =&gt; $key, $value</dt> 
<dd>This chunk type is repeated at the beginning of the file and used to declare various facts about the profiling run. The only one that's really interesting is &quot;ticks_per_sec&quot; that tell you how to convert the $ticks values into seconds. <p>The attributes reported are:</p> </dd>
</dl> <dl> 
<dt>basetime =&gt; $time</dt> 
<dd>The time (epoch based) when the profiled perl process started. It's the same value as $^T.</dd> 
<dt>xs_version =&gt; $ver</dt> 
<dd>The version of the Devel::NYTProf used for profiling.</dd> 
<dt>perl_version =&gt; $ver</dt> 
<dd>The version of perl used for profiling. This is a string like &quot;5.10.1&quot;.</dd> 
<dt>clock_id =&gt; $num</dt> 
<dd>What kind of clock was used to profile the program. Will be -1 for the default clock.</dd> 
<dt>ticks_per_sec =&gt; $num</dt> 
<dd>Divide the $ticks values in TIME_BLOCK/TIME_LINE by this number to convert the time to seconds.</dd> 
<dt>nv_size =&gt; 8</dt> 
<dd>The $Config{nv_size} of the perl that wrote this file. This value must match for the perl that reads the file as well.</dd> 
<dt>application =&gt; $string</dt> 
<dd>The path to the program that ran; same as $0 in the program itself.</dd>
</dl> 
<dl> 
<dt>OPTION =&gt; $key, $value</dt> 
<dd>This chunk type is repeated at the beginning of the file and used to record the options, e.g. set via the NYTPROF env var, that were effect during the profiling run.</dd> 
<dt>START_DEFLATE</dt> 
<dd>This chunk just say that from now on all chunks have been compressed in the file.</dd> 
<dt>PID_START =&gt; $pid, $parent_pid, $start_time</dt> 
<dd>The process with the given $pid starts running (under the profiler). <p>Dates from the way forking used to be supported. Likely to get deprecated when we get better support for tracking the time the sub profiler and statement profiler were actually active. (Which is needed to calculate percentages.)</p> </dd> 
<dt>NEW_FID =&gt; $fid, $eval_fid, $eval_line, $flags, $size, $mtime, $name</dt> 
<dd>Files are represented by integers called 'fid' (File IDs) and this chunk declares the mapping between these numbers and file path names.</dd> 
<dt>TIME_BLOCK =&gt; $ticks, $fid, $line, $block_line, $sub_line</dt> 
 
<dt>TIME_LINE =&gt; $ticks, $fid, $line</dt> 
<dd>A TIME_BLOCK or TIME_LINE chunk is output each time the execution of the program leaves a statement.</dd> 
<dt>DISCOUNT</dt> 
<dd>Indicates that the next TIME_BLOCK or TIME_LINE should not increment the &quot;number of times the statement was executed&quot;. See the 'leave' option.</dd> 
<dt>SUB_INFO =&gt; $fid, $first_line, $last_line, $name</dt> 
<dd>At the end of the run the profiler will output chunks that report on the perl subroutines defined in all the files visited while profiling. See also %DB::sub in perldebguts.</dd> 
<dt>SUB_CALLERS =&gt; $fid, $line, $count, $incl_time, $excl_time, $reci_time, $rec_depth, $name, $caller_name</dt> 
<dd>At the end of the run the profiler will output chunks that report on where subroutines were called from.</dd> 
<dt>SRC_LINE =&gt; $fid, $line, $text</dt> 
<dd>Used to reproduce the source code of the files and evals profiled. Requires perl 5.8.9+ or 5.10.1+ or 5.12 or later. For earlier versions of perl the source code of &quot;perl -e '...'&quot; and &quot;perl -&quot; 'files' is available if the &quot;use_db_sub=1&quot; option was used when profiling.</dd> 
<dt>PID_END =&gt; $pid, $end_time</dt> 
<dd>The process with the given $pid is done running. See the description of PID_START above.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Devel::NYTProf, Devel::NYTProf::Data</p> <h2>AUTHOR</h2>
<p><b>Gisle Aas</b></p> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright (C) 2008 by Adam Kaplan and The New York Times Company.
 Copyright (C) 2008 by Tim Bunce, Ireland.
 Copyright (C) 2008 by Gisle Aas
</pre>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
