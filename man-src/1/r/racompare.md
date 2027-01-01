---
title: "racompare(1)"
name: "racompare"
section: "1"
letter: "r"
url: "/docs/linux/man/1-racompare/"
description: "racompare – display and compare sorted network flow data"
---

<p><b>racompare</b> - display and compare sorted network flow data</p> <h2>SYNOPSIS</h2>
<pre><code>racompare -r baseline:argus.data.file [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Racompare</b> reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from an <i>argus-file</i>, or from a remote data source, and compares sorted list of network flow records against flow baselines. When read from a file, <b>racompare</b> displays the resulting flow caches when the file is completed, updating its status display line with each input. When reading from a live argus data stream, <b>racompare</b> will display data, asynchronously in realtime, as it is received from the source.</p>
<p>Flow data is aggregated as its read, (see <b>racluster.1</b>), using the same aggregation model for the baseline as the input data for comparison, resulting in a single line for each network transaction encountered in the data stream. The default sorting key is matched packets per flow, but other keys can be used instead. Like <b>ratop</b> when reading realtime flows from a remote source, flow records that have been idle for more than the default 60s are removed. Various output options, such as the specific columns of data to display, the entry idle timeout value, the screen refresh rate, etc ... are all configurable.</p>
<p><b>racompare</b> uses <b>ncurses</b> and <b>readline.3</b>, when available, to provide an <b>emacs.1</b> or <b>vi.1</b> look and feel for displaying, navigating and modifying network flow data. Configure these features using <b>readline's</b> configuruation strategy, .inputrc in the home directory. See 'man readline'.</p>
<p>While running <b>racompare</b> a lot of help can be obtained from the on-line help system, using the &quot;:h&quot; command.</p>
 <h2>OPTIONS</h2>
<p>Command line option specifications are processed from left to right. Options can be specified more than once. If conflicting options are specified, later specifications override earlier ones. This makes it viable to create a shell alias for <b>racompare</b> with preferred defaults specified, then override those preferred defaults as desired on the command line.</p>
<p><b>racompare</b>, like all ra based clients, supports a number of <b>ra options</b> including filtering of input argus records through a terminating filter expression, and the ability to specify the output style, format and contents for printing data. See <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> for a complete description of <b>ra options</b>. <b>racompare(1)</b> specific options are:</p>

<dl> 
<dt><b>-m</b><i> aggregation object</i></dt> 
<dd>Supported aggregation objects are:</dd>
</dl>
 <dl> 
<dt><b>none</b></dt> 
<dd>use a null flow key.</dd> 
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
<dt><b>preserve</b></dt> 
<dd>Preserve fields when aggregating matching flow data.</dd> 
<dt><b>nopreserve</b></dt> 
<dd>Do not preserve fields when aggregating matching flow data.</dd> 
<dt><b>norep</b></dt> 
<dd>Do not generate an aggregate statistic for each flow. This is used primarily when the output represents a single object. Primarily used when merging status records to generate single flows that represent single transactions.</dd> 
<dt><b>rmon</b></dt> 
<dd>Generate data suitable for producing RMON types of metrics.</dd> 
<dt><b>nocurses</b></dt> 
<dd>Do not use the curses interface to present data. This option is primarily used when debugging racompare, to get around the issues of screen maniuplation within a debugger like gdb or lldb.</dd>
</dl> <h2>DISPLAY</h2>
<p>The first several lines of the <b>racompare</b> display show global state. The top line shows how racompare is running, with the list of command line options that are in effect. In the upper most right corner is the current time. The next line is the column title line, that labels each column. The bottom line is the command line, where you will see and prepare ':' commands. The line above the bottom line is the status line, showing the number of flows that are in the <b>racompare</b> process queue, display queue, the total number of flows read, the rate of flow records read, and the current status, whether it is Active, reading records, or Idle, when all input is complete. This line can be toggled on or off using ^G.</p>
<p>Flows caches are displayed one per row and are sorted by total pkts, by default. <b>racompare</b> sorting can be configured using the <i>rarc</i> variable RA_SORT_ALGORITHMS, or by using the &quot;:P&quot; command.</p>
<p><b>racompare</b> supports 3 basic filters. Like all other ra* programs, <b>racompare</b> will send its command line filter to its remote argus data sources, to limit the load on the wire. This is the &quot;remote&quot; filter. Also, <b>racompare</b> supports a &quot;local&quot; filter, that is applied to flow record input. Normally this is used when the remote argus data source doesn't support the syntax of the specific filter. <b>racompare</b> also support a &quot;display&quot; filter, that is used to select which flow records are to be displayed. This filter does not have any impact on the internal flow caches that <b>racompare</b> is tracking, so you can change the &quot;display&quot; filter at any time and see the current state of other flows.</p>
 <h2>COLOR</h2>
<p><b>racompare</b> supports color which is configured using the rarc file. The RA_COLOR_CONFIG file is a fall through specification of flow filters and field color definitions. For flows that match a filter, specific fields in the row will be painted the configured color. Because the filter specification supports the &quot; cont &quot; directive, a single row can be painted by any number of color definitions.</p>
<p>When color is enabled <b>racompare</b> will attempt to color IP addresses to indicate that local host address, and the local network. This is very helpful in mobile host installations, where you may not know what IP address has been assigned the localhost. <b>racompare</b> also supports coloring local addresses based on the RA_LOCAL rarc variable.</p>
<p>See racolor.conf.5.</p>

 <h2>ARGUS EVENTS</h2>
<p>Introduced in argus-3.0.8, <b>racompare</b> supports correlating specific ARGUS_EVENT data with flow data, which can be turned on through the use of the RA_CORRELATE_EVENTS rarc variable. <b>racompare</b> will process argus-lsof event data generated by host bourne argi, and label flow data with user, pid and process name metadata. While experimental, it is production level functionality, and can be used with other ra* programs to enhance flow data with host os process information. See argus-3.0.8 documentation on ARGUS_EVENTS.</p>

 <h2>EXAMPLES</h2>
<dl> 
<dt>racompare -r argus.file -s rank stime dur:14 saddr daddr proto pkts bytes</dt> 
<dd> <p>Read the file argus.file, and display the resulting aggregated and sorted list of flow records, using the default sorting methods.</p>  </dd> 
<dt>racompare -S localhost</dt> 
<dd>Run racompare as a live display of realtime flow traffic.  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p> <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-rarc/">rarc</a>(5) <a href="/docs/linux/man/1-racluster/">racluster</a>(1) racluster.conf(5) <a href="/docs/linux/man/3-readline/">readline</a>(3)</p>
