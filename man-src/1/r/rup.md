---
title: "rup(1)"
name: "rup"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rup/"
description: "rup – remote uptime display"
---

<p>rup – remote uptime display</p> <h2>SYNOPSIS</h2>
<pre><code>rup { -u | -v | hosts ... }</code></pre><h2>DESCRIPTION</h2>
<p><b>rup</b> displays a summary of the current status of a particular host or all hosts on the local network. <br/> The output shows how long the system has been up, the number of users currently on the system (if the system is running the current version of <b>rpc.rstatd(8)</b>), and the load averages. <br/> The load average numbers give the number of jobs in the run queue averaged over 1, 5 and 15 minutes. <br/> The <b>rpc.rstatd(8)</b> daemon must be running on the remote host for this command to work. <br/> <b>rup</b> uses an RPC protocol defined in /usr/include/rpcsvc/rstat.x</p> <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>prints the current version of rup and exits</dd> 
<dt><b>-u</b></dt> 
<dd>broadcasts for infornmation from machines capable of returning users information implemented in the newest version of rpc.rstatd</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>rup: RPC: Program not registered</dt> 
<dd>The <b>rpc.rstatd(8)</b> daemon has not been started on the remote host.</dd> 
<dt>rup: RPC: Timed out</dt> 
<dd>A communication error occurred. Either the network is excessively congested, or the <b>rpc.rstatd(8)</b> daemon has terminated on the remote host.</dd> 
<dt>rup: RPC: Port mapper failure - RPC: Timed out</dt> 
<dd>The remote host is not running the portmapper (see <b>rpc.rstatd(8)</b>) and cannot accomodate any RPC-based services. The host may be down.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>portmap(8)</b>, <b>rpc.rstatd(8)</b>, <b><a href="/docs/linux/man/8-inetd/">inetd</a>(8)</b></p> <h2>HISTORY</h2>
<p>The <b>rup</b> command appeared in <b>SunOS</b>.</p> <h2>BUGS</h2>
<p>The sorting options are not implemented.</p> <h2>AUTHOR</h2>
<p>Adam Migus (amigus@cs.mun.ca)</p>
