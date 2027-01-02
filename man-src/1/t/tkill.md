---
title: "tkill(1)"
name: "tkill"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tkill/"
description: "tkill – Terminate LAM on one node."
---

<p>tkill – Terminate LAM on one node.</p> <h2>SYNOPSIS</h2>
<pre><code>tkill [-dhvN] [-f killfile]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Turn on debugging mode. This implies -v.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the command help menu.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-N</b></dt> 
<dd>Pretend; do not take action.</dd> 
<dt><b>-f killfile</b></dt> 
<dd>Use killfile as the name of the kill file.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>tkill</i> tool terminates the LAM session started by hboot(1) on the local node. <i>tkill</i> makes use of a kill file created by the LAM kernel, which contains the process identifiers of every LAM process in ASCII format. A SIGHUP (see <a href="/docs/linux/man/3-signal/">signal</a>(3)) signal is sent to every process listed in the kill file. <i>tkill</i> waits a short period of time for each process to die. By adding the debug option, the user can see the final disposition of each process. The mission is accomplished if all processes end up dead.</p>
<p>In LAM, the first process to be killed is always the kernel. When the kernel receives its termination signal, it propagates the signal to all of its constituent processes. Therefore, <i>tkill</i> will ordinarily be racing the kernel to kill all other processes. This redundant aspect of <i>tkill</i> allows it to be used as a general purpose tool in association with hboot(1).</p> <h2>FILES</h2>
<dl> 
<dt>/tmp/lam-$USER@hostname</dt> 
<dd>the kill file, created by the kernel, where $USER is the userid, and hostname is the name of the local machine</dd>
</dl> <h2>SEE ALSO</h2>
<p>hboot(1), lam-helpfile(5)</p>
