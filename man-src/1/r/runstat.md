---
title: "runstat(1)"
name: "runstat"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runstat/"
description: "runstat – collect statistics about execution of a process"
---

<p>runstat – collect statistics about execution of a process</p>
 <h2>SYNOPSYS</h2>
<p><b>runstat</b> [ <b>-h</b> ]</p>
<p><b>runstat</b> [ <b>-d</b> ] [ <b>-f </b><i>pathname</i> ] <i>command</i> [ <i>args</i> ]</p>
 <h2>DESCRIPTION</h2>
<p><b>runstat</b> tries to execute a command in a subprocess, and upon termination of the subprocess collects some statistics about that subprocess, and writes them to a file.</p>
<p>These statistics include time of execution, exit status, and elapsed time to execute, as well as use of various OS resources.</p>
 <h2>USAGE</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd> <p>Debug mode; send log messages to standard error as well as to the system log.</p>  </dd> 
<dt><b>-f </b><i>pathname</i></dt> 
<dd> <p>Specifies the pathname of the file to save the statistics to. The default is to create a file in /tmp/cronutils-$USER with the name of the command, and suffix &quot;.stat&quot;.</p>  </dd> 
<dt><b>-h</b></dt> 
<dd> <p>Prints some basic help.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>runalarm</b>(1), <b>runlock</b>(1), <b><a href="/docs/linux/man/2-getrusage/">getrusage</a></b>(2)</p>
 <h2>AUTHOR</h2>
<p><b>runstat</b> was written by Jamie Wilkinson &lt;jaq@google.com&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>This program is copyright (C) 2010 Google, Inc.</p>
<p>It is licensed under the Apache License, Version 2.0</p>
