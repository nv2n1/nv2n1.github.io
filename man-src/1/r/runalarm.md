---
title: "runalarm(1)"
name: "runalarm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runalarm/"
description: "runalarm – enforce a time limit on execution of a process"
---

<p>runalarm – enforce a time limit on execution of a process</p>
 <h2>SYNOPSYS</h2>
<p><b>runalarm</b> [ <b>-h</b> ]</p>
<p><b>runalarm</b> [ <b>-d</b> ] [ <b>-t </b><i>timeout</i> ] <i>command</i> [ <i>args</i> ]</p>
 <h2>DESCRIPTION</h2>
<p><b>runalarm</b> tries to execute a command and, if the subprocess does not exit before a timer expires, tries to terminate that subprocess. Otherwise, the exit status of the command is returned.</p>
 <h2>USAGE</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd> <p>Debug mode; send log messages to standard error as well as to the system log.</p>  </dd> 
<dt><b>-t </b><i>timeout</i></dt> 
<dd> <p>Specifies the duration, in seconds, for <b>runalarm</b> to allow the command to run. The default is 1d duration (86400 seconds).</p>  </dd> 
<dt><b>-h</b></dt> 
<dd> <p>Prints some basic help.</p>  </dd>
</dl> <h2>BUGS</h2>
<p>Sending SIGALRM to <b>runalarm</b> before the timer has expired will cause the subprocess to be killed.</p>
 <h2>SEE ALSO</h2>
<p><b>runlock</b>(1), <b>runstat</b>(1)</p>
 <h2>AUTHOR</h2>
<p><b>runalarm</b> was written by Jamie Wilkinson &lt;jaq@google.com&gt;, based on some Python code by Craig Silverstein</p>
 <h2>COPYRIGHT</h2>
<p>This program is copyright (C) 2000-2010 Google, Inc.</p>
<p>It is licensed under the Apache License, Version 2.0</p>
