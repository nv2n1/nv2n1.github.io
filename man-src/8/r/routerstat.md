---
title: "routerstat(8)"
name: "routerstat"
section: "8"
letter: "r"
url: "/docs/linux/man/8-routerstat/"
description: "routerstat – print Lustre router statistics"
---

<p>routerstat – print Lustre router statistics</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>routerstat</code></td> <td>[<i>INTERVAL</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>routerstat</b> displays LNET router statistics. If no <i>INTERVAL</i> is specified, the statistics are sampled and printed only once; otherwise, statistics are sampled and printed every <i>interval</i> seconds. Type Control-C to stop statistics printing.</p>
<p>Output includes the following fields:</p>
<dl> 
<dt><b>M</b> -</dt> 
<dd>Number of messages currently being processed by LNET (The maximum number of messages ever processed by LNET concurrently)</dd> 
<dt><b>E</b> -</dt> 
<dd>Number of LNET errors</dd> 
<dt><b>S</b> -</dt> 
<dd>Total size (length) of messages sent in bytes. Number of messages sent</dd> 
<dt><b>R</b> -</dt> 
<dd>Total size (length) of messages received in bytes. Number of messages received</dd> 
<dt><b>F</b> -</dt> 
<dd>Total size (length) of messages routed in bytes. Number of messages routed</dd> 
<dt><b>D</b> -</dt> 
<dd>Total size (length) of messages dropped in bytes. Number of messages dropped</dd>
</dl>
<p>When an <i>interval</i> is specified, additional lines of statistics are printed including the following fields:</p>
<dl> 
<dt><b>M</b> -</dt> 
<dd>Number of messages currently being processed by LNET (The maximum number of messages ever processed by LNET concurrently)</dd> 
<dt><b>E</b> -</dt> 
<dd>Number of LNET errors per second</dd> 
<dt><b>S</b> -</dt> 
<dd>Rate of data sent in Mbytes per second. Count of messages sent per second</dd> 
<dt><b>R</b> -</dt> 
<dd>Rate of data received in Mbytes per second. Count of messages received per second</dd> 
<dt><b>F</b> -</dt> 
<dd>Rate of data routed in Mbytes per second. Count of messages routed per second</dd> 
<dt><b>D</b> -</dt> 
<dd>Rate of data dropped in Mbytes per second. Count of messages dropped per second</dd>
</dl> <h2>FILES</h2>
<p>/proc/sys/lnet/stats</p> <h2>EXAMPLES</h2>
<pre><b># routerstat 1</b>
M 0(13) E 0 S 117379184/4250 R 878480/4356 F 0/0 D 0/0
M   0( 13) E 0 S    7.00/     7 R    0.00/    14 F    0.00/     0 D 0.00/0
M   0( 13) E 0 S    7.00/     7 R    0.00/    14 F    0.00/     0 D 0.00/0
M   0( 13) E 0 S    8.00/     8 R    0.00/    16 F    0.00/     0 D 0.00/0
M   0( 13) E 0 S    7.00/     7 R    0.00/    14 F    0.00/     0 D 0.00/0
M   0( 13) E 0 S    7.00/     7 R    0.00/    14 F    0.00/     0 D 0.00/0
M   0( 13) E 0 S    7.00/     7 R    0.00/    14 F    0.00/     0 D 0.00/0
M   0( 13) E 0 S    7.00/     7 R    0.00/    14 F    0.00/     0 D 0.00/0
M   0( 13) E 0 S    8.00/     8 R    0.00/    16 F    0.00/     0 D 0.00/0
M   0( 13) E 0 S    7.00/     7 R    0.00/    14 F    0.00/     0 D 0.00/0
...
</pre> <h2>AVAILABILITY</h2>
<p><b>routerstat</b> is part of the <b>lustre</b>(7) filesystem package since release 0.7.0</p>
