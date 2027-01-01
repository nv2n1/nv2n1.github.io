---
title: "IPC::Run3::ProfReporter(3)"
name: "ipc-run3-profreporter"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-run3-profreporter/"
description: "IPC::Run3::ProfReporter – base class for handling profiling data"
---

<p>IPC::Run3::ProfReporter – base class for handling profiling data</p>  <h2>DESCRIPTION</h2>
<p>See IPC::Run3::ProfPP and for an example subclass.</p>
<p>This class just notes and accumulates times; subclasses use methods like &quot;handle_app_call&quot;, &quot;handle_run_exit&quot; and &quot;handle_app_exit&quot; to emit reports on it. The default methods for these handlers are noops.</p>
<p>If run from the command line, a reporter will be created and run on each logfile given as a command line parameter or on run3.out if none are given.</p>
<p>This allows reports to be run like:</p>

<pre>    perl -MIPC::Run3::ProfPP -e1
    perl -MIPC::Run3::ProfPP -e1 foo.out bar.out
</pre>
<p>Use &quot;-&quot; to read from STDIN (the log file format is meant to be moderately greppable):</p>

<pre>    grep &quot;^cvs &quot; run3.out perl -MIPC::Run3::ProfPP -e1 -
</pre>
<p>Use --app to show only application level statistics (ie don't emit a report section for each command run).</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;IPC::Run3::ProfReporter-&gt;new&quot;</dt> 
<dd>Returns a new profile reporting object.</dd> 
<dt>&quot;$reporter-&gt;handle_app_call( ... )&quot;</dt> 
 
<dt>&quot;$reporter-&gt;handle_app_exit( ... )&quot;</dt> 
 
<dt>&quot;$reporter-&gt;handle_run_exit( ... )&quot;</dt> 
<dd>These methods are called by the handled events (see below).</dd> 
<dt>&quot;$reporter-&gt;app_call(\@cmd, $time)&quot;</dt> 
 
<dt>&quot;$reporter-&gt;app_exit($time)&quot;</dt> 
 
<dt>&quot;$reporter-&gt;run_exit(@times)&quot;</dt> 
<dd> <pre>   $self-&gt;app_call( $time );
   my $time = $self-&gt;get_app_call_time;
    </pre> <p>Sets the time (in floating point seconds) when the application, <b>run3()</b>, or <b>system()</b> was called or exited. If no time parameter is passed, uses IPC::Run3's time routine.</p> <p>Use get_...() to retrieve these values (and _accum values, too). This is a separate method to speed the execution time of the setters just a bit.</p> </dd> 
<dt>&quot;$reporter-&gt;get_run_count()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_app_call_time()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_app_exit_time()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_app_cmd()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_app_time()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_app_cumulative_time()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_run_call_time()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_run_exit_time()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_run_time()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_run_cumulative_time()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_sys_call_time()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_sys_exit_time()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_sys_time()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_sys_cumulative_time()&quot;</dt> 
 
<dt>&quot;$reporter-&gt;get_run_cmd()&quot;</dt> 

</dl>  <h2>COPYRIGHT</h2>
<pre>    Copyright 2003, R. Barrie Slaymaker, Jr., All Rights Reserved
</pre> <h2>LICENSE</h2>
<p>You may use this module under the terms of the BSD, Artistic, or GPL licenses, any version.</p> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p>
