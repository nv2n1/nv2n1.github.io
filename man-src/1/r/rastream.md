---

title: "rastream(1)"
name: "rastream"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rastream/"
description: "rastream – stream block processor for argus(8) data."
---

<p><b>rastream</b> - stream block processor for <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data.</p> <h2>SYNOPSIS</h2>
<pre><code>rastream [[-M splitmode] [splitmode options]] [-f file processing program -B secs] [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Rastream</b> reads <b>argus</b> data from an <i>argus-data</i> source, and splits the resulting output into consecutive sections of records based on size, count time, or flow event, writing the output into a set of output-files.</p>
<p><b>Rastream</b> provides the option to run a program against the output files, <b>seconds</b> after the file is understood to be finished. The program must be specified in a manner so that <b>rastream</b> can find it, either within the system $PATH, or provided as a full pathname.</p>
<p>By default, <b>rastream</b> splits the stream by output file record count, putting 10,000 records of input into each <b>argus</b> output file, or standard out, as needed. The behavior is similar to the unix split.1 command.</p>
<p>The output files' name consists of a prefix, which is specified using the <i>-w</i> <i>ra option</i>, and a suffix, which is created for each resulting file. If no prefix is provided, then <b>rastream</b> will use 'x' as the default prefix. The suffix that is used is determined by the mode of operation. When <b>rastream</b> is using the default count mode or the size mode, the suffix is a group of letters 'aa', ´ab´, and so on, such that concatenating the output files in sorted order by file name produces the original input file. If <b>rastream</b> will need to create more output files than are allowed by the default suffix strategy, more letters will be added, in order to accomodate the needed files. When the mode is <b>time</b> mode, the default output filename suffix is '%Y.%m.%d.%h.%m.%s', which is used by strftime() to create an output filename that is time oriented. This default is overrided by adding a '%' extension to the name provided on the commandline using the <i>-w</i> option.</p>
<p>When standard out is specified, using <i>-w -</i>, <b>rastream</b> will output a single <b>argus-stream</b> with START and STOP argus management records inserted appropriately to indicate where the output is split. See <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> for more information on output stream formats.</p>
<p>When <b>rastream</b> is spliting on output record count (the default), the number of records is specified as an ordinal counter, the default is 10,000 records. When <b>rastream</b> is spliting based on the maximum output file size, the size is specified as bytes. The scale of the bytes can be specified by appending 'b', 'k' and 'm' to the number provided.</p>
<p>When <b>rastream</b> is spliting based on time, the time period is specified with the option, and can be any period based in seconds (s), minutes (m), hours (h), days (d), weeks (w), months (M) or years (y). <b>Rastream</b> will create and modify records as required to split on prescribed time boundaries. If any record spans a time boundary, the record is split and the metrics are adjusted using a uniform distribution model to distribute the statistics between the two records. Care is taken to avoid records with zero packet and byte counts, that could result from roundoff error.</p>
<p>When <b>rastream</b> is spliting based on flow event, the flow that acts as the event marker is specified using a standard <b>ra</b> filter expression, that is bounded by quotes (&quot;). Records that preceed the first flow event in the data stream are written to the specified output file, and then new files are generated with the flow event record being the first record of the new file. This method will allow you to use wire events as triggers for spliting data.</p>
 <h2>RASTREAM SPECIFIC OPTIONS</h2>
<p>Rastream, like all ra based clients, supports a number of <b>ra options</b> including remote data access, reading from multiple files and filtering of input argus records through a terminating filter expression. <b><a href="/docs/linux/man/1-rastream/">rastream</a>(1)</b> specific options are:</p>
<dl> 
<dt><b>-a</b><i> suffix length</i></dt> 
<dd>Starting append suffix length. The default is 2 characters.</dd> 
<dt><b>-B</b><i> duration</i></dt> 
<dd>Buffer hold time before processing. This value is usually in the 5-15 second range and provides time for rastream to sort records and schedule outputfile processing. The number is derived from the larges FAR status interval of all the argus data sources encountered.  </dd> 
<dt><b>-f</b><i> program</i></dt> 
<dd>Post processing program. <b>rastream</b>, will execute this program just after closing the output file, passing the full path to the closed output file as a parameter, using this convention: <pre>   program -r /full/path/to/closed/file
    </pre> This allows you to post-process the output file in an automated fashion. <p>Generally, this program can do anything you like, such as aggregating and correcting flow records, labeling records for semantic enhancement, indexing the files, using programs like rasqltimeindex(), and compressing the files. Traditionally, the program has been a shell-script, perl program, or php script, so that it can be easily modified, on the fly, but it can be any executable that can handle the &quot;-r filename&quot; parameter convention. The program should provides its own accountability and error logging, so that you know that things are working as you expect.</p> <p><b>rastream</b> must have a path to the program, the program must be executable, and <b>rastream</b> must have permission to run the program for this strategy to be successful.</p> <p>An example rastream.sh is provided in the ./support/Config directory.</p>  </dd> 
<dt><b>-M</b><i> splitmode</i></dt> 
<dd>Supported spliting modes are: <pre>   <b>    count &lt;num&gt;</b>
   <b>     size &lt;size&gt;</b>
   <b>     time &lt;period&gt;</b>
   <b>     flow &quot;filter-expression&quot;</b></pre> </dd> 
<dt><b>-M</b><i> lock[=nonblock]</i></dt> 
<dd><b>Rastream</b> has additional functionality for file locking. If the lock mode is &quot;nonblock&quot;, a failed lock results in rastream writing to a temporary file, instead. When all input has been processed the temporary files are addressed. For each temporary file rastream again attempts to lock the intended output file, but this time it blocks until the file is available. The contents of the temporary file are appended to the target file and the temporary file removed. No guarantees are made that the resulting output file contains all records in start-time order and additional processing may be required. <p>Multiple instances of rastream can concurrently request locks for the same set of files, but in different orders, resulting in deadlock. Non-blocking locks address the deadlock scenario. The blocking locks used during cleanup are aquired singly, avoiding any opportunity for deadlock, and in the vast majority of cases will be aquired for a small subset of output files.</p> </dd> 
<dt><b>-w</b><i> filename</i></dt> 
<dd><b>Rastream</b> supports an extended <i>-w</i> option that allows for output record contents to be inserted into the output filename. Specified using '$' (dollar) notation, any printable field can be used. Care should be taken to honor any shell escape requirements when specifying on the command line. See <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> for the list of printable fields. <p>Another extended feature, when using <b>time</b> mode, <b>rastream</b> will process the supplied filename using <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b>, so that time fields can be inserted into the resulting output filename.</p>  </dd>
</dl> <h2>INVOCATION</h2>
<p>This invocation reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from <b>inputfile</b> and splits the <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data stream based on output file size of no greater than 1 Megabyte. The resulting output files have a prefix of <i>argus.</i> and suffix that starts with 'aa'. The single trailing '.' is significant.</p>
<pre> 
   <b>rastream</b> -r inputfile -M size 1m -w argus.
 </pre>
<p>This invocation splits <b>inputfile</b> based on hard 10 minute time boundaries. The resulting output files are created with a prefix of <i>/archive/%Y/%m/%d/argus.</i> and the suffix is <i>%H.%M.%S</i>. The values will be supplied based on the time in the record being written out.</p>
<pre>  
   <b>rastream</b> -r * -M time 10m -w &quot;/archive/%Y/%m/%d/argus.%H.%M.%S&quot;
 </pre>
<p>This invocation splits <b>inputfile</b> based on the argus source identifier. The resulting output files are created with a prefix of <i>/archive/Source Identifier/argus.</i> and the default suffix starting with &quot;aa&quot;. The source identifier will be supplied based on the contents of the record being exported.</p>
<pre>  
   <b>rastream</b> -r * -M time 10m -w &quot;/archive/$srcid/argus.&quot;
 </pre>
<p>This invocation splits <b>inputfile</b> based on a flow event marker. The resulting output files are created with a prefix of 'outfile.' and the default suffix starting with &quot;aa&quot;. Whenever a ping to a specific host is seen in the stream, a new output file is generated.</p>
<pre>  
   <b>rastream</b> -r * -M flow &quot;echo and host 1.2.3.4&quot; -w outfile.
 </pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>
 <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
