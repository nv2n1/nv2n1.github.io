---
title: "IPC::Run3::ProfLogger(3)"
name: "ipc-run3-proflogger"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-run3-proflogger/"
description: "IPC::Run3::ProfLogger – write profiling data to a log file"
---

<p>IPC::Run3::ProfLogger – write profiling data to a log file</p> <h2>SYNOPSIS</h2>
<pre><code> use IPC::Run3::ProfLogger;
 my $logger = IPC::Run3::ProfLogger-&gt;new;  ## write to "run3.out"
 my $logger = IPC::Run3::ProfLogger-&gt;new( Destination =&gt; $fn );
 $logger-&gt;app_call( \@cmd, $time );
 $logger-&gt;run_exit( \@cmd1, @times1 );
 $logger-&gt;run_exit( \@cmd1, @times1 );
 $logger-&gt;app_exit( $time );</code></pre><h2>DESCRIPTION</h2>
<p>Used by IPC::Run3 to write a profiling log file. Does not generate reports or maintain statistics; its meant to have minimal overhead.</p>
<p>Its API is compatible with a tiny subset of the other IPC::Run profiling classes.</p> <h2>METHODS</h2> <h3>&quot;IPC::Run3::ProfLogger-&gt;new( ... )&quot;</h3> <h3>&quot;$logger-&gt;run_exit( ... )&quot;</h3> <h3>&quot;$logger-&gt;app_exit( $arg )&quot;</h3> <h3>&quot;$logger-&gt;app_call( $t, @args)&quot;</h3>  <h2>COPYRIGHT</h2>
<p>Copyright 2003, R. Barrie Slaymaker, Jr., All Rights Reserved</p> <h2>LICENSE</h2>
<p>You may use this module under the terms of the BSD, Artistic, or GPL licenses, any version.</p> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p>
