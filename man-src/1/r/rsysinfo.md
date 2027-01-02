---
title: "rsysinfo(1)"
name: "rsysinfo"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsysinfo/"
description: "rsysinfo – remote system information display"
---

<p>rsysinfo – remote system information display</p> <h2>SYNOPSIS</h2>
<pre><code>rsysinfo [ host | -v ]</code></pre><h2>DESCRIPTION</h2>
<p><b>rsysinfo</b> displays a summary of the kernel statistics of a particular host. <br/> The output shows how long the system has been up, load averages, cpu usage in jiffies, pages from and to the disk, the number of interupts recieved, and the number of context switches. <br/> The load average numbers give the number of jobs in the run queue averaged over 1, 5 and 15 minutes, all other fields are appropriatly labelled. <br/> The <b>rpc.rstatd(8)</b> daemon must be running on the remote host for this command to work. <br/> <b>rsysinfo</b> uses an RPC protocol defined in /usr/include/rpcsvc/rstat.x</p> <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>prints the current version of rsysinfo and exits</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>rsysinfo: RPC: Program not registered</dt> 
<dd>The <b>rpc.rstatd(8)</b> daemon has not been started on the remote host.</dd> 
<dt>rsysinfo: RPC: Timed out</dt> 
<dd>A communication error occurred. Either the network is excessively congested, or the <b>rpc.rstatd(8)</b> daemon has terminated on the remote host.</dd> 
<dt>rsysinfo: RPC: Port mapper failure - RPC: Timed out</dt> 
<dd>The remote host is not running the portmapper (see <b>rpc.rstatd(8)</b>) and cannot accomodate any RPC-based services. The host may be down.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>portmap(8)</b>, <b>rpc.rstatd(8)</b>, <b><a href="/docs/linux/man/8-inetd/">inetd</a>(8)</b></p> <h2>HISTORY</h2>
<p>The <b>rsysinfo</b> command written for <b>Linux</b>.</p> <h2>AUTHOR</h2>
<p>Adam Migus (amigus@cs.mun.ca)</p>
