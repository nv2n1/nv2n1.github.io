---
title: "sctp_test(1)"
name: "sctp_test"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sctp_test/"
description: "sctp_test – Send and receive messages via SCTP"
---

<p>sctp_test – Send and receive messages via SCTP</p>
 <h2>SYNOPSIS</h2>
<pre><code>sctp_test -H -P -h -p -l|s</code></pre><h2>DESCRIPTION</h2><p> This is a userspace test application for the SCTP Linux kernel reference implementation.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-H <i>local-addr</i></dt> 
 
<dt>-P <i>local-port</i></dt> 
 
<dt>-h <i>remote-addr</i></dt> 
 
<dt>-p <i>remote-port</i></dt> 
 
<dt>-s</dt> 
<dd>Act as client</dd> 
<dt>-l</dt> 
<dd>Listen for connections (server)</dd> 
<dt>-a <i>assoc_pattern</i></dt> 
<dd>assoc_pattern in the mixed mode 0 = sequential ascending(default) 1 = random</dd> 
<dt>-d <i>debug</i></dt> 
<dd>0 = none 1 = min(default) 2 = max</dd> 
<dt>-c <i>testcase</i></dt> 
<dd>0 = 1 byte packets. 1 = 1352 byte packets. <br/> (fragmentation point for an i/f with 1500 as mtu.) 2 = 1353 byte packets. <br/> (min. size at which fragmentation occurs <br/> for an i/f with 1500 as mtu.) 3 = Sequence of 1, 1353, 32768 byte packets. 4 = Sequence of following size packets. <br/> (1, 1000, 2000, 3000, 5000, 10000,15000, 20000, 25000, 32768) 5 = 32768 byte packets. <br/> (default max receive window size.) 6 = random size packets.</dd> 
<dt>-ve <i>value</i></dt> 
<dd>Packets of specifed size.</dd> 
<dt>-m <i>msgsize</i></dt> 
<dd>(1500-65515, default value 32768)</dd> 
<dt>-x <i>number_of_repeats</i></dt> 
 
<dt>-o <i>order_pattern</i></dt> 
<dd>0 = all unordered(default) 1 = all ordered 2 = alternating 3 = random <i>-t <i>stream_pattern</i></i> <br/> 0 = sequential ascending(default) <br/> 1 = random <i>-M <i>max_stream</i></i> (default value 0) <i>-r <i>seed</i></i> (default 0, use time()) <i>-L <i>num_ports</i></i> (default value 0). Run the mixed mode <i>-S <i>num_ports</i></i> (default value 0). Run the mixed mode <i>-D</i> Drain. If in client mode do a read following send.  </dd>
</dl> <h2>USAGE</h2>
<p><b>server:</b> <b>sctp_test -H <i>local_addr</i> -P <i>local_port</i> -l</b></p>

<p><b>client:</b> <b>sctp_test -H <i>local_addr</i> -P <i>local_port</i> -h <i>remote_addr</i></b> <br/> -p <i>remote-port</i> -s</p>
 <h2>AUTHOR</h2>
<p>Michael Biebl &lt;biebl@debian.org&gt;</p>
