---
title: "pscap(8)"
name: "pscap"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pscap/"
description: "pscap – a program to see capabilities"
---

<p>pscap – a program to see capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>pscap [ -a ] [ -p pid ] [ --tree ]</code></pre><h2>DESCRIPTION</h2>
<p><b>pscap</b> is a program that prints out a report of process capabilities. If the application has any capabilities, it will be in the report. By giving a pid with the -p command line option, only the process specified with the pid is reported. If a process is not in the report, it has dropped all capabilities. If the process has partial capabilities, it is further examined to see if it has an open-ended bounding set. If this is found to be true, a '+' symbol is added. If the process has ambient capabilities, an '@' symbol is added.</p>
<p>The command name in the output may be followed by an asterisk mark (*). This mark denotes processes which run in child user namespaces (relative to the user namespace of pscap itself).</p>
<p>The <b>--tree</b> option causes the output of the program to be mapped into a tree structure so that the relationships between processes can be studied to see what capabilities might be leaked to child processes. In tree mode, each process label is shown as command(pid:account).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-netcap/">netcap</a></b>(8), <b><a href="/docs/linux/man/8-filecap/">filecap</a></b>(8), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b>ps</b>(8).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
