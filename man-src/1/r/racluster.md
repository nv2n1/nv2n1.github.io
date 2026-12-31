---

title: "racluster(1)"
name: "racluster"
section: "1"
letter: "r"
url: "/docs/linux/man/1-racluster/"
description: "racluster – aggregate argus(8) data files."
---

<p><b>racluster</b> - aggregate <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data files.</p> <h2>SYNOPSIS</h2>
<pre><code>racluster [-f conf] [-m agr(s)] [-M mode(s)] [-P procnum] [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Racluster</b> reads <b>argus</b> data from an <i>argus-data</i> source, and clusters/merges the records based on the flow key criteria specified either on the command line, or in a racluster configuration file, and outputs a valid <i>argus-stream</i>. This tool is primarily used for data mining, data management and report generation.</p>
<p>The default action is to merge status records from the same flow and argus probe, providing in some cases huge data reduction with limited loss of flow information. Racluster provides the ability to modify the flow model key, either using the &quot;-m&quot; option, or in the racluster.conf file, allowing records to be clustered based on any number of attributes. This supports the development of important reports, such as MPLS LSP usage statistics, DiffServe flow marking policy verification, VLAN group behavior, IP distance related measurements, routing loop detection, traceroute path data recovery, and complex availability/reachability reports, to name just a few useful applications.</p>
<p>Please see racluster.conf.5 for detailed information regarding racluster configuration.</p>
 <h2>OPTIONS</h2>
<p>Racluster, like all ra based clients, supports a number of <b>ra options</b> including filtering of input argus records through a terminating filter expression, and the ability to specify the output style, format and contents for printing data. See <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> for a complete description of <b>ra options</b>. <b><a href="/docs/linux/man/1-racluster/">racluster</a>(1)</b> specific options are:</p>

<dl> 
<dt><b>-f</b><i> racluster.conf</i></dt> 
<dd>Specify an aggregation definition configuration. see racluster.conf.5</dd>
</dl><dl> 
<dt><b>-m</b><i> aggregation object</i></dt> 
<dd>Supported aggregation objects are:</dd>
</dl>
 <dl> 
<dt><b>none</b></dt> 
<dd>do not merge records (results in no aggregation).</dd> 
<dt><b>all</b></dt> 
<dd>merge all records into a single record.</dd> 
<dt><b>srcid</b></dt> 
<dd>argus source identifier.</dd> 
<dt><b>smac</b></dt> 
<dd>source mac(ether) addr.</dd> 
<dt><b>dmac</b></dt> 
<dd>destination mac(ether) addr.</dd> 
<dt><b>soui</b></dt> 
<dd>oui portion of the source mac(ether) addr.</dd> 
<dt><b>doui</b></dt> 
<dd>oui portion of the destination mac(ether) addr.</dd> 
<dt><b>smpls</b></dt> 
<dd>source mpls label.</dd> 
<dt><b>dmpls</b></dt> 
<dd>destination label addr.</dd> 
<dt><b>svlan</b></dt> 
<dd>source vlan label.</dd> 
<dt><b>dvlan</b></dt> 
<dd>destination vlan addr.</dd> 
<dt><b>saddr/[l|m]</b></dt> 
<dd>source IP addr/[cidr len | m.a.s.k].</dd> 
<dt><b>daddr/[l|m]</b></dt> 
<dd>destination IP addr/[cidr len | m.a.s.k].</dd> 
<dt><b>matrix/l</b></dt> 
<dd>sorted src and dst IP addr/cidr len.</dd> 
<dt><b>proto</b></dt> 
<dd>transaction protocol.</dd> 
<dt><b>sport</b></dt> 
<dd>source port number. Implies use of 'proto'.</dd> 
<dt><b>dport</b></dt> 
<dd>destination port number. Implies use of 'proto'.</dd> 
<dt><b>stos</b></dt> 
<dd>source TOS byte value.</dd> 
<dt><b>dtos</b></dt> 
<dd>destination TOS byte value.</dd> 
<dt><b>sttl</b></dt> 
<dd>src -&gt; dst TTL value.</dd> 
<dt><b>dttl</b></dt> 
<dd>dst -&gt; src TTL value.</dd> 
<dt><b>stcpb</b></dt> 
<dd>src -&gt; dst TCP base sequence number.</dd> 
<dt><b>dtcpb</b></dt> 
<dd>dst -&gt; src TCP base sequence number.</dd> 
<dt><b>inode[/l|m]]</b></dt> 
<dd>intermediate node IP addr/[cidr len | m.a.s.k], source of ICMP mapped events.</dd> 
<dt><b>sco</b></dt> 
<dd>source ARIN country code, if present.</dd> 
<dt><b>dco</b></dt> 
<dd>destination ARIN country code, if present.</dd> 
<dt><b>sas</b></dt> 
<dd>source node origin AS number, if available.</dd> 
<dt><b>das</b></dt> 
<dd>destination node origin AS number, if available.</dd> 
<dt><b>ias</b></dt> 
<dd>intermediate node origin AS number, if available.  </dd>
</dl> <dl> 
<dt><b>-M</b><i> modes</i></dt> 
<dd>Supported modes are:</dd>
</dl>
 <dl> 
<dt><b>correct</b></dt> 
<dd>Attempt to correct the direction of flows by also searching the reverse flow key, if a match isn't found in the cache. This mode is on by default when using the default full 5-tuple flow key definitions.</dd> 
<dt><b>nocorrect</b></dt> 
<dd>Turn off flow correction for direction. This mode is used by default if the flow key has been changed.</dd> 
<dt><b>norep</b></dt> 
<dd>Do not generate an aggregate statistic for each flow. This is used primarily when the output represents a single object. Primarily used when merging status records to generate single flows that represent single transactions.</dd> 
<dt><b>rmon</b></dt> 
<dd>Generate data suitable for producing RMON types of metrics.</dd> 
<dt><b>ind</b></dt> 
<dd>Process each input file independantly, so that after the end of each inputfile, racluster flushes its output.</dd> 
<dt><b>replace</b></dt> 
<dd>Replace each inputfile contents, with the aggregated output. The initial file compression status is maintained</dd>
</dl> <dl> 
<dt><b>-P</b><i>&lt;procnum&gt;</i></dt> 
<dd>Specify the number of processors to use for aggregation. Default is 1.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>Verbose operation, printing a line of output for each input file processed. Very useful when using the ra() -R option.</dd>
</dl>
 <h2>INVOCATION</h2>
<p>A sample invocation of <b><a href="/docs/linux/man/1-racluster/">racluster</a>(1)</b>. This call reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from <b>inputfile</b> and aggregates the TCP protocol based <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data. By default, <b><a href="/docs/linux/man/1-racluster/">racluster</a>(1)</b> merges using the standard 5-tuple flow key. This method is used to merge multiple status records into a single flow record per transaction.</p>

<pre>% ra -r argus.tcp.2012.02.13.12.20.00 
    StartTime      Dur Trans      Flgs  Proto        SrcAddr  Sport   Dir        DstAddr  Dport  TotPkts State 
 12:23:07.268    0.997     1  e i         tcp   192.168.0.68.59016     -&gt;  208.59.201.75.http        298   CON
 12:23:08.294    1.000     1  e           tcp   192.168.0.68.59016     -&gt;  208.59.201.75.http        111   CON
 12:23:09.294    0.991     1  e d         tcp   192.168.0.68.59016     -&gt;  208.59.201.75.http        637   CON
 12:23:10.331    0.330     1  e           tcp   192.168.0.68.59016     -&gt;  208.59.201.75.http         89   CON
 12:23:32.183    0.010     1  e           tcp   192.168.0.68.59016     -&gt;  208.59.201.75.http          3   FIN
% racluster -r argus.tcp.2012.02.13.12.20.00
    StartTime      Dur Trans      Flgs  Proto        SrcAddr  Sport   Dir        DstAddr  Dport  TotPkts State 
 12:23:07.268   24.925     5  e d         tcp   192.168.0.68.59016     -&gt;  208.59.201.75.http       1138   FIN
</pre>
<p>A sample invocation of <b><a href="/docs/linux/man/1-racluster/">racluster</a>(1)</b>. This call reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from <b>inputfile</b> and aggregates the TCP protocol based <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data, based on the source and destination address matrix and the protocol. It reports the metrics as a percent of the total.</p>

<pre>% racluster -r argus.2012.02.13.17.20.00 -m saddr/16 daddr proto -% \
       -s stime dur trans proto saddr dir daddr pkts state - tcp and port https
    StartTime      Dur   pTrans  Proto        SrcAddr  Dir        DstAddr  pTotPkts State 
 17:49:54.225    8.101   33.333    tcp 192.168.0.0/16   -&gt;   17.154.66.18    23.372   FIN
 17:48:42.607  179.761   13.333    tcp 192.168.0.0/16   -&gt;  17.172.224.25    31.052   FIN
 17:50:01.113    0.803    6.667    tcp 192.168.0.0/16   -&gt; 17.250.248.161     5.676   FIN
 17:49:54.525    1.153    6.667    tcp 192.168.0.0/16   -&gt;  64.12.173.137     5.509   FIN
 17:50:35.411  101.133   26.667    tcp 192.168.0.0/16   -&gt;  184.28.150.87    19.199   RST
 17:49:56.061   73.415    6.667    tcp 192.168.0.0/16   -&gt;   205.188.8.47    11.018   RST
 17:49:55.677    0.434    6.667    tcp 192.168.0.0/16   -&gt; 205.188.101.10     4.174   FIN
</pre>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><b>racluster.conf(5),</b> <b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>  <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
