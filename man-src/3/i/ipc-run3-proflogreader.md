---
title: "IPC::Run3::ProfLogReader(3)"
name: "ipc-run3-proflogreader"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-run3-proflogreader/"
description: "IPC::Run3::ProfLogReader – read and process a ProfLogger file"
---

<p>IPC::Run3::ProfLogReader – read and process a ProfLogger file</p> <h2>SYNOPSIS</h2>
<pre><code> use IPC::Run3::ProfLogReader;
 my $reader = IPC::Run3::ProfLogReader-&gt;new; ## use "run3.out"
 my $reader = IPC::Run3::ProfLogReader-&gt;new( Source =&gt; $fn );
 my $profiler = IPC::Run3::ProfPP;   ## For example
 my $reader   = IPC::Run3::ProfLogReader-&gt;new( ..., Handler =&gt; $p );
 $reader-&gt;read;
 $eaderr-&gt;read_all;</code></pre><h2>DESCRIPTION</h2>
<p>Reads a log file. Use the filename &quot;-&quot; to read from STDIN.</p> <h2>METHODS</h2> <h3>&quot;IPC::Run3::ProfLogReader-&gt;new( ... )&quot;</h3> <h3>&quot;$reader-&gt;set_handler( $handler )&quot;</h3> <h3>&quot;$reader-&gt;get_handler()&quot;</h3> <h3>&quot;$reader-&gt;read()&quot;</h3> <h3>&quot;$reader-&gt;read_all()&quot;</h3>
<p>This method reads until there is nothing left to read, and then returns true.</p>  <h2>COPYRIGHT</h2>
<pre>    Copyright 2003, R. Barrie Slaymaker, Jr., All Rights Reserved
</pre> <h2>LICENSE</h2>
<p>You may use this module under the terms of the BSD, Artistic, or GPL licenses, any version.</p> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p>
