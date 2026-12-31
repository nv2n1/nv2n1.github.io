---

title: "rasort(1)"
name: "rasort"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rasort/"
description: "rasort – sort argus(8) data file."
---

<p><b>rasort</b> - sort <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data file.</p> <h2>SYNOPSIS</h2>
<pre><code>rasort [[-M sortmode] [-m sort fields] ...] [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Rasort</b> reads <b>argus</b> data from an <i>argus-data</i> source, sorts the records based on the criteria specified on the command line, and outputs a valid <i>argus-stream</i>.</p> <h2>OPTIONS</h2>
<p>Rasort, like all ra based clients, supports a number of <b>ra options</b> including filtering of input argus records through a terminating filter expression. See <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> for a complete description of <b>ra options</b>. <b><a href="/docs/linux/man/1-rasort/">rasort</a>(1)</b> specific options are:</p>

<dl> 
<dt><b>-M replace</b></dt> 
<dd>Replace the existing file(s) with the sorted output(s).  </dd> 
<dt><b>-m</b><i> field [field ...]</i></dt> 
<dd>Supported sort fields are:</dd>
</dl>
 <dl> 
<dt><b>stime</b></dt> 
<dd>record start time &lt;default&gt;</dd> 
<dt><b>ltime</b></dt> 
<dd>record last time.</dd> 
<dt><b>trans</b></dt> 
<dd>aggregation record count.</dd> 
<dt><b>dur</b></dt> 
<dd>record total duration.</dd> 
<dt><b>avgdur</b></dt> 
<dd>record average duration.</dd> 
<dt><b>mindur</b></dt> 
<dd>record minimum duration.</dd> 
<dt><b>maxdur</b></dt> 
<dd>record maximum duration.</dd> 
<dt><b>smac</b></dt> 
<dd>source MAC addr.</dd> 
<dt><b>dmac</b></dt> 
<dd>destination MAC addr.</dd> 
<dt><b>soui</b></dt> 
<dd>oui portion of the source MAC addr.</dd> 
<dt><b>doui</b></dt> 
<dd>oui portion of the destination MAC addr.</dd> 
<dt><b>saddr[/cidr]</b></dt> 
<dd>source IP addr, with optional cidr specification for IPv4 addresses.</dd> 
<dt><b>daddr[/cidr]</b></dt> 
<dd>destination IP addr, with optional cidr specification for IPv4 addresses.</dd> 
<dt><b>proto</b></dt> 
<dd>transaction protocol.</dd> 
<dt><b>sport</b></dt> 
<dd>source port number.</dd> 
<dt><b>dport</b></dt> 
<dd>destination port number.</dd> 
<dt><b>stos</b></dt> 
<dd>source TOS byte value.</dd> 
<dt><b>dtos</b></dt> 
<dd>destination TOS byte value.</dd> 
<dt><b>sttl</b></dt> 
<dd>src -&gt; dst TTL value.</dd> 
<dt><b>dttl</b></dt> 
<dd>dst -&gt; src TTL value.</dd> 
<dt><b>bytes</b></dt> 
<dd>total transaction bytes.</dd> 
<dt><b>sbytes</b></dt> 
<dd>src -&gt; dst transaction bytes.</dd> 
<dt><b>dbytes</b></dt> 
<dd>dst -&gt; src transaction bytes.</dd> 
<dt><b>pkts</b></dt> 
<dd>total transaction packet count.</dd> 
<dt><b>spkts</b></dt> 
<dd>src -&gt; dst packet count.</dd> 
<dt><b>dpkts</b></dt> 
<dd>dst -&gt; src packet count.</dd> 
<dt><b>load</b></dt> 
<dd>bits per second.</dd> 
<dt><b>sload</b></dt> 
<dd>source bits per second.</dd> 
<dt><b>dload</b></dt> 
<dd>destination bits per second.</dd> 
<dt><b>loss</b></dt> 
<dd>pkts retransmitted or dropped.</dd> 
<dt><b>sloss</b></dt> 
<dd>source pkts retransmitted or dropped.</dd> 
<dt><b>dloss</b></dt> 
<dd>destination pkts retransmitted or dropped.</dd> 
<dt><b>ploss</b></dt> 
<dd>percent pkts retransmitted or dropped.</dd> 
<dt><b>sploss</b></dt> 
<dd>percent source pkts retransmitted or dropped.</dd> 
<dt><b>dploss</b></dt> 
<dd>percent destination pkts retransmitted or dropped.</dd> 
<dt><b>rate</b></dt> 
<dd>pkts per second.</dd> 
<dt><b>srate</b></dt> 
<dd>source pkts per second.</dd> 
<dt><b>drate</b></dt> 
<dd>destination pkts per second.</dd> 
<dt><b>tranref</b></dt> 
<dd>argus transaction reference number.</dd> 
<dt><b>seq</b></dt> 
<dd>argus sequence number.</dd> 
<dt><b>smpls</b></dt> 
<dd>source MPLS identifier.</dd> 
<dt><b>dmpls</b></dt> 
<dd>destination MPLS identifier.</dd> 
<dt><b>svlan</b></dt> 
<dd>source VLAN identifier.</dd> 
<dt><b>dvlan</b></dt> 
<dd>destination VLAN identifier.</dd> 
<dt><b>srcid</b></dt> 
<dd>argus source identifier.</dd> 
<dt><b>stcpb</b></dt> 
<dd>source TCP base sequence number.</dd> 
<dt><b>dtcpb</b></dt> 
<dd>destination TCP base sequence number.</dd> 
<dt><b>tcprtt</b></dt> 
<dd>TCP connection setup round-trip time.</dd> 
<dt><b>smeansz</b></dt> 
<dd>source mean packet size</dd> 
<dt><b>dmeansz</b></dt> 
<dd>destination mean packet size</dd> 
<dt><b>sco</b></dt> 
<dd>source country code</dd> 
<dt><b>dco</b></dt> 
<dd>destination country code</dd> 
<dt><b>sas</b></dt> 
<dd>source autonomous system number</dd> 
<dt><b>das</b></dt> 
<dd>destination autonomous system number  </dd>
</dl>  <h2>INVOCATION</h2>
<p>A sample invocation of <b><a href="/docs/linux/man/1-rasort/">rasort</a>(1)</b>. This call reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from <b>inputfile</b> and sorts the IP protocol based <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data, first by the destination IP address, then by the service (destination) port number and then by the source IP address, and writes the results to stdout. For most services, this arranges <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> formatted data by server, service, and then by client.</p>
<dl> 
<dt><b>rasort</b> -r inputfile -m daddr dport saddr - ip</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>  <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
