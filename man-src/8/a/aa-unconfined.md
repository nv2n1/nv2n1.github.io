---
title: "aa-unconfined(8)"
name: "aa-unconfined"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-unconfined/"
description: "aa-unconfined – output a list of processes with tcp or udp ports that do not have AppArmor profiles loaded"
---

<p>aa-unconfined – output a list of processes with tcp or udp ports that do not have AppArmor profiles loaded</p> <h2>SYNOPSIS</h2>
<pre><code>aa-unconfined [options] [--with-ss | --with-netstat]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--paranoid</b></dt> 
<dd>Displays all processes visible from <i>/proc</i> filesystem, and whether they are confined by a profile or &quot;not confined&quot;. Equivalent to <i>--show=all</i>.</dd> 
<dt><b>--show=(all|network|server|client)</b></dt> 
<dd>Determines the set of processes to be displayed. <p><i>--show=all</i> show all processes is equivalent to <i>--paranoid</i></p> <p><i>--show=network</i> show only process with any sockets open.</p> <p><i>--show=server</i> show only processes with listening sockets open. This is the <b>default</b> value if <i>--show=</i> or <i>--paranoid</i> are not specified.</p> <p><i>--show=client</i> show only processes with non-listening sockets open.</p> </dd> 
<dt><b>--with-ss</b></dt> 
<dd>Use the <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8) command to find processes listening on network sockets (the default).</dd> 
<dt><b>--with-netstat</b></dt> 
<dd>Use the <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8) command to find processes listening on network sockets. This is also what aa-unconfined will fall back to when <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8) is not available.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>aa-unconfined</b> will use <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8) to determine which processes have open network sockets and do not have AppArmor profiles loaded into the kernel.</p> <h2>BUGS</h2>
<p><b>aa-unconfined</b> must be run as root to retrieve the process executable link from the <i>/proc</i> filesystem. This program is susceptible to race conditions of several flavours: an unlinked executable will be mishandled; an executable started before an AppArmor profile is loaded will not appear in the output, despite running without confinement; a process that dies between the <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8) and further checks will be mishandled. This program only lists processes using TCP and UDP. In short, this program is unsuitable for forensics use and is provided only as an aid to profiling all network-accessible processes in the lab.</p>
<p>If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ss/">ss</a></b>(8), <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8), <b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa_change_hat</b>(2), and &lt;https://wiki.apparmor.net&gt;.</p>
