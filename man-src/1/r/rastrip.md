---

title: "rastrip(1)"
name: "rastrip"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rastrip/"
description: "rastrip – strip argus(8) data file."
---

<p><b>rastrip</b> - strip <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data file.</p> <h2>SYNOPSIS</h2>
<pre><code>rastrip [-M [replace] [+|-]dsr [-M ...]] [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Rastrip</b> reads <b>argus</b> data from an <i>argus-data</i> source, strips the records based on the criteria specified on the command line, and outputs a valid <i>argus-stream</i>. This is useful to reduce the size of argus data files. Rastrip always removes argus management transactions, thus having the same effect as a 'not man' filter expression.</p> <h2>OPTIONS</h2>
<p>Rastrip, like all ra based clients, supports a number of <b>ra options</b> including filtering of input argus records through a terminating filter expression. See <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> for a complete description of <b>ra options</b>. <b><a href="/docs/linux/man/1-rastrip/">rastrip</a>(1)</b> specific options are:</p>

<dl> 
<dt><b>-M [+|-]dsr</b></dt> 
<dd>Strip specified dsr (data set record). <p>Supported dsrs are:</p> </dd>
</dl>
 <dl> 
<dt><b>flow</b></dt> 
<dd>flow key data (proto, saddr, sport, dir, daddr, dport)</dd> 
<dt><b>time</b></dt> 
<dd>time stamp fields (stime, ltime).</dd> 
<dt><b>metric</b></dt> 
<dd>basic ([s|d]bytes, [s|d]pkts, [s|d]rate, [s|d]load)</dd> 
<dt><b>agr</b></dt> 
<dd>aggregation stats (trans, avgdur, mindur, maxdur, stdev).</dd> 
<dt><b>net</b></dt> 
<dd>network objects (tcp, esp, rtp, icmp data).</dd> 
<dt><b>vlan</b></dt> 
<dd>VLAN tag data</dd> 
<dt><b>mpls</b></dt> 
<dd>MPLS label data</dd> 
<dt><b>jitter</b></dt> 
<dd>Jitter data ([s|d]jit, [s|d]intpkt)</dd> 
<dt><b>ipattr</b></dt> 
<dd>IP attributes ([s|d]ipid, [s|d]tos, [s|d]dsb, [s|d]ttl)</dd> 
<dt><b>suser</b></dt> 
<dd>src user captured data bytes (suser)</dd> 
<dt><b>duser</b></dt> 
<dd>dst captured user data bytes (duser)</dd> 
<dt><b>mac</b></dt> 
<dd>MAC addresses (smac, dmac)</dd> 
<dt><b>icmp</b></dt> 
<dd>ICMP specific data (icmpmap, inode)</dd> 
<dt><b>encaps</b></dt> 
<dd>Flow encapsulation type indications</dd>
</dl> <p>In the default mode, without the -M option, rastrip removes the following default set of dsrs: encaps, agr, vlan, mpls, mac, icmp, ipattr, jitter, suser, duser</p>

<dl> 
<dt><b>-M replace</b></dt> 
<dd>Replace the existing file with the newly striped file.  </dd>
</dl> <h2>INVOCATION</h2>
<p>A sample invocation of <b><a href="/docs/linux/man/1-rastrip/">rastrip</a>(1)</b>. This call reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from <b>inputfile</b> and strips the default dsr set but keeps MAC addresses and writes the result to <b>outputfile</b>:</p>
<p><b>rastrip -M +mac -r inputfile -w outputfile</b></p>
<p>This call removes only captured user data and timings and writes the result to stdout:</p>
<p><b>rastrip -M -suser -M -duser -M -time -r inputfile</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>  <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
