---
title: "tc-simple(8)"
name: "tc-simple"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-simple/"
description: "simple – basic example action"
---

<p>simple – basic example action</p> <h2>SYNOPSIS</h2>
<p>tc ... action simple [ sdata STRING ] [ index INDEX ] [ CONTROL ]</p><p>CONTROL := { reclassify | pipe | drop | continue | ok }</p><h2>DESCRIPTION</h2>
<p>This is a pedagogical example rather than an actually useful action. Upon every access, it prints the given <i>STRING</i> which may be of arbitrary length.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>sdata</b><i> STRING</i></dt> 
<dd>The actual string to print.</dd> 
<dt><b>index</b><i> INDEX</i></dt> 
<dd>Optional action index value.</dd> 
<dt><i>CONTROL</i></dt> 
<dd>Indicate how <b>tc</b> should proceed after executing the action. For a description of the possible <i>CONTROL</i> values, see <b><a href="/docs/linux/man/8-tc-actions/">tc-actions</a></b>(8).</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example makes the kernel yell &quot;Incoming ICMP!&quot; every time it sees an incoming ICMP on eth0. Steps are:</p>
<dl> 
<dt>1)</dt> 
<dd>Add an ingress qdisc point to eth0</dd> 
<dt>2)</dt> 
<dd>Start a chain on ingress of eth0 that first matches ICMP then invokes the simple action to shout.</dd> 
<dt>3)</dt> 
<dd>display stats and show that no packet has been seen by the action</dd> 
<dt>4)</dt> 
<dd>Send one ping packet to google (expect to receive a response back)</dd> 
<dt>5)</dt> 
<dd>grep the logs to see the logged message</dd> 
<dt>6)</dt> 
<dd>display stats again and observe increment by 1  <pre>  $ tc qdisc add dev eth0 ingress
  $ tc filter add dev eth0 parent ffff: protocol ip prio 5 \
	 u32 match ip protocol 1 0xff flowid 1:1 action simple sdata &quot;Incoming ICMP&quot;
  $ sudo tc -s filter ls dev eth0 parent ffff:
   filter protocol ip pref 5 u32
   filter protocol ip pref 5 u32 fh 800: ht divisor 1
   filter protocol ip pref 5 u32 fh 800::800 order 2048 key ht 800 bkt 0 flowid 1:1
     match 00010000/00ff0000 at 8
	action order 1: Simple &lt;Incoming ICMP&gt;
	 index 4 ref 1 bind 1 installed 29 sec used 29 sec
	 Action statistics:
		Sent 0 bytes 0 pkt (dropped 0, overlimits 0 requeues 0)
		backlog 0b 0p requeues 0
  $ ping -c 1 www.google.ca
  PING www.google.ca (74.125.225.120) 56(84) bytes of data.
  64 bytes from ord08s08-in-f24.1e100.net (74.125.225.120): icmp_req=1 ttl=53 time=31.3 ms
  --- www.google.ca ping statistics ---
  1 packets transmitted, 1 received, 0% packet loss, time 0ms
  rtt min/avg/max/mdev = 31.316/31.316/31.316/0.000 ms
  $ dmesg | grep simple
  [135354.473951] simple: Incoming ICMP_1
  $ sudo tc/tc -s filter ls dev eth0 parent ffff:
  filter protocol ip pref 5 u32
  filter protocol ip pref 5 u32 fh 800: ht divisor 1
  filter protocol ip pref 5 u32 fh 800::800 order 2048 key ht 800 bkt 0 flowid 1:1
    match 00010000/00ff0000 at 8
	action order 1: Simple &lt;Incoming ICMP&gt;
	 index 4 ref 1 bind 1 installed 206 sec used 67 sec
	Action statistics:
	Sent 84 bytes 1 pkt (dropped 0, overlimits 0 requeues 0)
	backlog 0b 0p requeues 0
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8) <b><a href="/docs/linux/man/8-tc-actions/">tc-actions</a></b>(8)</p>
