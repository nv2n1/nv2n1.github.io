---
title: "llstat(8)"
name: "llstat"
section: "8"
letter: "l"
url: "/docs/linux/man/8-llstat/"
description: "llstat – print Lustre statistics"
---

<p>llstat – print Lustre statistics</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>llstat</code></td> <td>[<b>-c</b>] [<b>-g</b>] [<b>-i</b> <i>INTERVAL</i>] <i>STATS_FILE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>llstat</b> can display statistics from any of several lustre stats files that share a common format, updated every <i>INTERVAL</i> seconds. Use control-C to stop statistics printing.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Clear the stats file first.</dd> 
<dt><b>-i</b><i> INTERVAL</i></dt> 
<dd>Polling period in seconds.</dd> 
<dt><b>-g</b></dt> 
<dd>Graphable output format.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help information.</dd> 
<dt><i>STATS_FILE</i></dt> 
<dd>Either the full path to a stats file, or the shorthand: <i>mds</i> or <i>ost</i>.</dd>
</dl> <h2>FILES</h2>
<pre>llite.*.stats
lwp.*.stats
mdc.*.stats
obdfilter.*.stats
osc.*.stats
osd-ldiskfs.*.stats
osp.*.stats
ldlm.services.*.stats
mds.MDS.*.stats
ost.OSS.*.stats
</pre> <h2>EXAMPLES</h2>
<p>To monitor the OST RPC stats every second:</p> <pre><b># llstat -i 1 ost</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>llstat</b> is part of the <b>lustre</b>(7) filesystem package since release 0.8.0</p> <h2>SEE ALSO</h2>
<p><b>lljobstat</b>(8)</p>
