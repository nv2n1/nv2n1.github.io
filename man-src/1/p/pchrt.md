---

title: "pchrt(1)"
name: "pchrt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pchrt/"
description: "pchrt – manipulate the real-time attributes of a process (python-schedutils)"
---

<p><b>pchrt - manipulate the real-time attributes of a process (python-schedutils)</b></p> <h2>SYNOPSIS</h2>
<pre><code>pchrt [options] [prio] [pid | cmd [args...]]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-b, --batch</b></dt> 
<dd>set policy to SCHED_BATCH</dd> 
<dt><b>-f, --fifo</b></dt> 
<dd>set policy to SCHED_FIFO</dd> 
<dt><b>-i, --idle</b></dt> 
<dd>set policy to SCHED_IDLE</dd> 
<dt><b>-p, --pid</b></dt> 
<dd>operate on existing given pid</dd> 
<dt><b>-m, --max</b></dt> 
<dd>show min and max valid priorities</dd> 
<dt><b>-o, --other</b></dt> 
<dd>set policy to SCHED_OTHER</dd> 
<dt><b>-r, --rr</b></dt> 
<dd>set policy to SCHED_RR (default)</dd> 
<dt><b>-R, --reset-on-fork</b></dt> 
<dd>set SCHED_RESET_ON_FORK for FIFO or RR</dd> 
<dt><b>-h, --help</b></dt> 
<dd>display help</dd> 
<dt><b>Note:</b></dt> 
<dd>You must give a priority if changing policy.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chrt/">chrt</a></b>(1)</p> <h2>AUTHOR</h2>
<p>pchrt was written by Arnaldo Carvalho de Melo &lt;acme@redhat.com&gt; <br/> as part of python-schedutils</p>
<p>This manual page was written by John Kacur &lt;jkacur@redhat.com&gt;</p>
<p>Report bugs and send patches to &lt;tuna-devel@lists.fedorahosted.org&gt;</p>
