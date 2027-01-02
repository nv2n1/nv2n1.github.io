---
title: "logprn(1)"
name: "logprn"
section: "1"
letter: "l"
url: "/docs/linux/man/1-logprn/"
description: "logprn – merge Common-Log Format web logs based on time-stamps"
---

<p>logprn – merge Common-Log Format web logs based on time-stamps</p>
 <h2>SYNOPSIS</h2>
<pre><code>logprn logfile idle-time[:max-wait] command</code></pre><h2>DESCRIPTION</h2>
<p>The <b>logprn</b> program is designed to print new data that is appended to log files. It will wait until a specified amount of time has elapsed since the last write to the file before printing the data. It will print the data by pipeing it to a specified command. The command will be run by <a href="/docs/linux/man/3-popen/">popen</a>(3) so the usual shell commands will operate (whether this is a bug or a feature is a matter of opinion).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>logfile</b></dt> 
<dd>specifies a file to read data from. It should be a regular file not a pipe, device, or anything else.</dd> 
<dt><b>idle-time</b></dt> 
 
<dt><b>max-wait</b></dt> 
 
<dt><b>command</b></dt> 

</dl> <h2>EXIT STATUS</h2>
<p><b>0</b> Never happens, this program will run forever.</p>
<p><b>1</b> Bad command-line parameters or couldn't stat the log file on startup - couldn't start the program.</p>
<p><b>2</b> File disappeared or became unreadable at run-time.</p>
<p><b>3</b> Can't run the specified command.</p> <h2>AUTHOR</h2>
<p>This program, its manual page, and the Debian package were written by Russell Coker &lt;russell@coker.com.au&gt;.</p>
 <h2>BUGS</h2>
<p>Uses <b>popen (3)</b> but I consider this a feature not a bug.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-popen/">popen</a></b>(3)</p>
