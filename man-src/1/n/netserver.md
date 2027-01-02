---
title: "netserver(1)"
name: "netserver"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netserver/"
description: "netserver – a network performance benchmark server"
---

<p>netserver – a network performance benchmark server</p>
 <h2>SYNOPSIS</h2>
<pre><code>netserver [-4] [-6] [-d] [-h] [-L name,family] [-p portnum] [-v verbosity] [-V]</code></pre><h2>DESCRIPTION</h2>
<p><b>Netserver</b> listens for connections from a <b>netperf</b> benchmark, and responds accordingly. It can either be run from <b>inetd</b> or as a standalone daemon (with the -p flag). If run from <b>inetd</b> the -p option should not be used.</p>
 <h3>OPTIONS</h3>
<dl> 
<dt><b>-4</b></dt> 
<dd>Use AF_INET (aka IPv4) addressing for the control and possibly data connections.</dd> 
<dt><b>-6</b></dt> 
<dd>Use AF_INET6 (aka IPv6) addressing for the control and possibly data connections.</dd> 
<dt><b>-d</b></dt> 
<dd>Increase the quantity of debugging output displayed during a test (possibly at the expense of performance).</dd> 
<dt><b>-h</b></dt> 
<dd>Display a usage string, and exit.</dd> 
<dt><b>-L name,family</b></dt> 
<dd>Set the local name and/or address family for the socket used for the control connection.</dd> 
<dt><b>-p portnum</b></dt> 
<dd>Listen on the specified port. This is used when running as a standalone daemon.</dd> 
<dt><b>-v verbosity</b></dt> 
<dd>Set the verbosity level for the test.</dd> 
<dt><b>-V</b></dt> 
<dd>Display the netperf version and exit.  </dd>
</dl> <h2>BUGS</h2>
<p>No known bugs at this time. If you think you have found a bug, please report it to either netperf-talk@netperf.org or netperf-feedback@netperf.org.</p>
 <h2>SEE ALSO</h2>
<p><b>netperf</b>(1) <br/> <i>Netperf: A Network Performance Benchmark</i> <br/> http://www.netperf.org/</p>
 <h2>AUTHORS</h2>
<p>HP Information Networks Division - Networking Performance Team. <br/> Rick Jones	&lt;rick.jones2@hp.com&gt; <br/> Karen Choy	HP IND <br/> Dave Shield	&lt;daves@csc.liv.ac.uk&gt;	(man pages) <br/> Others too numerous to mention here - see the AUTHORS file</p>
