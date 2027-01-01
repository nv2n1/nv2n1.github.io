---
title: "pidproxy(1)"
name: "pidproxy"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pidproxy/"
description: "pidproxy – Supervisor pidproxy Documentation"
---

<p>pidproxy – Supervisor pidproxy Documentation</p>
<p>Supervisor is a client/server system that allows its users to monitor and control a number of processes on UNIX-like operating systems.</p>
<p>It shares some of the same goals of programs like launchd, daemontools, and runit. Unlike some of these programs, it is not meant to be run as a substitute for <b>init</b> as &quot;process id 1&quot;. Instead it is meant to be used to control processes related to a project or a customer, and is meant to start like any other program at boot time.</p> <h2>OVERVIEW</h2> <h3><b>pidproxy</b> Program</h3>
<p>Some processes (like <b>mysqld</b>) ignore signals sent to the actual process which is spawned by <b>supervisord</b>. Instead, a &quot;special&quot; thread/process is created by these kinds of programs which is responsible for handling signals. This is problematic because <b>supervisord</b> can only kill a process which it creates itself. If a process created by <b>supervisord</b> creates its own child processes, <b>supervisord</b> cannot kill them.</p>
<p>Fortunately, these types of programs typically write a &quot;pidfile&quot; which contains the &quot;special&quot; process' PID, and is meant to be read and used in order to kill the process. As a workaround for this case, a special <b>pidproxy</b> program can handle startup of these kinds of processes. The <b>pidproxy</b> program is a small shim that starts a process, and upon the receipt of a signal, sends the signal to the pid provided in a pidfile. A sample configuration program entry for a pidproxy-enabled program is provided below.</p> 
<pre>[program:mysql]
command=/path/to/pidproxy /path/to/pidfile /path/to/mysqld_safe
</pre>
<p>The <b>pidproxy</b> program is put into your configuration's <b>$BINDIR</b> when supervisor is installed (it is a &quot;console script&quot;).</p> <h2>GLOSSARY</h2> <dl> 
<dt><b>daemontools</b></dt> 
<dd>A <i>process control system by D.J. Bernstein</i>.</dd> 
<dt><b>runit</b></dt> 
<dd>A <i>process control system</i>.</dd>
</dl><h2>AUTHOR</h2>
<p>This man page was created by Orestis Ioannou &lt;orestis@oioannou.com&gt; using the official documentation.</p> <h2>COPYRIGHT</h2>
<p>2004-2015, Agendaless Consulting and Contributors</p>
