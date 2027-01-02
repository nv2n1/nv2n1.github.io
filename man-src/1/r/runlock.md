---
title: "runlock(1)"
name: "runlock"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runlock/"
description: "runlock – prevent concurrent execution of a process"
---

<p>runlock – prevent concurrent execution of a process</p>
 <h2>SYNOPSYS</h2>
<p><b>runlock</b> [ <b>-h</b> ]</p>
<p><b>runlock</b> [ <b>-d</b> ] [ <b>-f </b><i>pathname</i> ] [ <b>-t </b><i>timeout</i> ] <i>command</i> [ <i>args</i> ]</p>
 <h2>DESCRIPTION</h2>
<p><b>runlock</b> tries to hold an exclusive lock while it executes a command. Subsequent execution of <b>runlock</b> with the same lock, while that lock is held, will cause the new instance of <b>runlock</b> to terminate with a failure exit code. Otherwise, the exit code of the subprocess is returned.</p>
 <h2>USAGE</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd> <p>Debug mode; send log messages to standard error as well as to the system log.</p>  </dd> 
<dt><b>-f </b><i>pathname</i></dt> 
<dd> <p>Specifies the pathname of the file to use as a lock file. The default is to create a lock file in /tmp/cronutils-$USER with the name of the command, and suffix &quot;.pid&quot;.</p>  </dd> 
<dt><b>-t </b><i>timeout</i></dt> 
<dd> <p>Specifies the duration, in seconds, for <b>runlock</b> to wait before giving up on trying to acquire the lock. The default is 5 seconds.</p>  </dd> 
<dt><b>-h</b></dt> 
<dd> <p>Prints some basic help.</p>  </dd>
</dl> <h2>BUGS</h2>
<p>Sending SIGALRM to <b>runlock</b> before the timer has expired will cause the subprocess to be killed.</p>
 <h2>SEE ALSO</h2>
<p><b>runalarm</b>(1), <b>runstat</b>(1)</p>
 <h2>AUTHOR</h2>
<p><b>runlock</b> was written by Jamie Wilkinson &lt;jaq@google.com&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>This program is copyright (C) 2010 Google, Inc.</p>
<p>It is licensed under the Apache License, Version 2.0</p>
