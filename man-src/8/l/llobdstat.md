---
title: "llobdstat(8)"
name: "llobdstat"
section: "8"
letter: "l"
url: "/docs/linux/man/8-llobdstat/"
description: "llobdstat – display OST statistics"
---

<p>llobdstat – display OST statistics</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>llobdstat</code></td> <td><i>ost_name</i> [<i>interval</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>llobdstat</b> displays a line of OST statistics for the given <i>OST_NAME</i> every <i>INTERVAL</i> seconds. It should be run directly on an OSS node. Type control-C to stop statistics printing.</p> <h2>EXAMPLES</h2>
<pre><b># llobdstat liane-OST0002 1</b>
/usr/bin/llobdstat on liane-OST0002
Processor counters run at 2800.189 MHz
Read: 1.21431e+07, Write: 9.93363e+08, create/destroy: 24/1499, stat: 34, punch: 18
[NOTE: cx: create, dx: destroy, st: statfs, pu: punch ]
Timestamp   Read-delta  ReadRate  Write-delta  WriteRate
--------------------------------------------------------
1217026053    0.00MB    0.00MB/s     0.00MB    0.00MB/s
1217026054    0.00MB    0.00MB/s     0.00MB    0.00MB/s
1217026055    0.00MB    0.00MB/s     0.00MB    0.00MB/s
1217026056    0.00MB    0.00MB/s     0.00MB    0.00MB/s
1217026057    0.00MB    0.00MB/s     0.00MB    0.00MB/s
1217026058    0.00MB    0.00MB/s     0.00MB    0.00MB/s
1217026059    0.00MB    0.00MB/s     0.00MB    0.00MB/s st:1
...
</pre> <h2>AVAILABILITY</h2>
<p><b>llobdstat</b> is part of the <b>lustre</b>(7) filesystem package since release 0.8.0</p> <h2>SEE ALSO</h2>
<p><b>lljobstat</b>(8)</p>
