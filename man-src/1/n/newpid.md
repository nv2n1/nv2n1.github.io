---
title: "newpid(1)"
name: "newpid"
section: "1"
letter: "n"
url: "/docs/linux/man/1-newpid/"
description: "newpid – launch a command in a new PID namespace"
---

<p>newpid – launch a command in a new PID namespace</p> <h2>SYNOPSIS</h2>
<pre><code>newpid [-inNu] command</code></pre><h2>DESCRIPTION</h2>
<p><b>newpid</b> uses the <b>clone(CLONE_NEWPID)</b> syscall to launch a command in a new PID namespace. The <b>/proc</b> filesystem is remounted so the new process IDs are also visible there.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Use <b>CLONE_NEWIPC</b> to run in a new IPC namespace.</dd> 
<dt><b>-n</b></dt> 
<dd>Use <b>CLONE_NEWNET</b> to run in a new network namespace.</dd> 
<dt><b>-N</b> <b>newpid</b><i>name</i></dt> 
<dd>Use <b>CLONE_NEWNET</b> to run in a new network namespace, and join an existing network namespace. The name must start with <b>newpid</b>.</dd> 
<dt><b>-u</b></dt> 
<dd>Use <b>CLONE_NEWUTS</b> to run in a new UTS namespace.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> $ newpid ps aux
 USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
 myon         1  0.0  0.0   4080    84 pts/3    S+   12:15   0:00 newpid ps aux
 myon         2  0.0  0.0  19984  1316 pts/3    R+   12:15   0:00 ps aux
 $ ./newpid -n ip link
 1: lo: &lt;LOOPBACK,UP,LOWER_UP&gt; mtu 65536 qdisc noqueue state UNKNOWN mode DEFAULT group default
     link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Christoph Berg &lt;myon@debian.org&gt;</p>
