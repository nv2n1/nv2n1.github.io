---
title: "px(1)"
name: "px"
section: "1"
letter: "p"
url: "/docs/linux/man/1-px/"
description: "px – list running processes and show process metadata"
---

<p><code>px</code> – list running processes and show process metadata</p> <h2>SYNOPSIS</h2>
<pre><code>px [--debug] px [--debug] filter px [--debug] PID</code></pre><h2>DESCRIPTION</h2>
<p>The <code>px</code> utility lists processes running on the system, to the standard output. If stdout is a terminal, output will be truncated at terminal window width.</p>
<p>Without any arguments, <code>px</code> lists all processes on the system.</p>
<p>If you specify a <var>filter</var> the output will contain only processes matching that filter.</p>
<p>The <var>filter</var> can be a user name or part of a command line. For example, ‘<code>px java</code>’ will list all Java processes, and ‘<code>px root</code>’ will list all of root's processes.</p>
<p>Running <code>px</code> <var>PID</var> will show you information about a given process:</p>
<ul> <li>The process tree; parents and children</li> <li>Start time, run time and CPU usage</li> <li>List of other processes started around the same time as this one</li> <li>List of users logged in when the process was started</li> <li>Where stdin, stdout and stderr is pointing</li> <li>Network connections</li> <li>IPC connections (sockets, pipes and local network connections) and which processes are at the other end of those</li>
</ul> <h2>PROCESS NAMING</h2>
<p><code>px</code> tries to be helpful about naming processes, and avoid printing names of various VMs.</p>
<p>For example, if you do ‘<code>java -jar foo.jar</code>’, <code>px</code> will show this process as ‘<code>foo.jar</code>’ rather than ‘<code>java</code>’.</p>
<p><code>px</code> parses command lines from:</p>
<ul> <li>Java</li> <li>Python</li> <li>Node</li> <li>Ruby</li> <li>Various shells</li> <li>Perl</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ptop/">ptop</a>(1), pxtree(1)</p> <h2>HOMEPAGE</h2>
<p><code>px</code> lives at http://github.com/walles/px</p>
