---
title: "ng_source(4)"
name: "ng_source"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_source/"
description: "ng_source – netgraph node for traffic generation"
---

<p><code>ng_source</code> – netgraph node for traffic generation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_source.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>source</code> node acts as a source of packets according to the parameters set up using control messages and input packets. The <code>ng_source</code> node type is used primarily for testing and benchmarking.</p> <h2>HOOKS</h2>
<p>The <code>source</code> node has two hooks: <var>input</var> and <var>output</var>. The <var>output</var> hook must remain connected, its disconnection will shutdown the node.</p> <h2>OPERATION</h2>
<p>The operation of the node is as follows. Packets received on the <var>input</var> hook are queued internally. When <var>output</var> hook is connected, <code>ng_source</code> node assumes that its neighbour node is of ng_ether(4) node type. The neighbour is queried for its interface name. The <code>ng_source</code> node then uses queue of the interface for its evil purposes. The <code>ng_source</code> node also disables <var>autosrc</var> option on neighbour ng_ether(4) node. If interface name cannot be obtained automatically, it should be configured explicitly with the <code>NGM_SOURCE_SETIFACE</code> control message, and <var>autosrc</var> should be turned off on ng_ether(4) node manually.</p>
<p>Once interface is configured, upon receipt of a <code>NGM_SOURCE_START</code> control message the node starts sending the previously queued packets out the <var>output</var> hook on every clock tick as fast as the connected interface will take them. While active, on every clock tick the node checks the available space in the interface queue and sends that many packets out its <var>output</var> hook. Once the number of packets indicated in the start message has been sent, or upon receipt of a <code>NGM_SOURCE_STOP</code> message, the node stops sending data.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages as well as the following, which must be sent with the <code>NGM_SOURCE_COOKIE</code> attached.</p>
<dl> 
<dt><code>NGM_SOURCE_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>Returns a structure containing the following fields: <dl> 
<dt><var>outOctets</var></dt> 
<dd>The number of octets/bytes sent out the <var>output</var> hook.</dd> 
<dt><var>outFrames</var></dt> 
<dd>The number of frames/packets sent out the <var>output</var> hook.</dd> 
<dt><var>queueOctets</var></dt> 
<dd>The number of octets queued from the <var>input</var> hook.</dd> 
<dt><var>queueFrames</var></dt> 
<dd>The number of frames queued from the <var>input</var> hook.</dd> 
<dt><var>startTime</var></dt> 
<dd>The time the last start message was received.</dd> 
<dt><var>endTime</var></dt> 
<dd>The time the last end message was received or the output packet count was reached.</dd> 
<dt><var>elapsedTime</var></dt> 
<dd>Either <var>endTime</var> <code>-</code> <var>startTime</var> or current time - <var>startTime</var>.</dd> </dl> </dd> 
<dt><code>NGM_SOURCE_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>Clears and resets the statistics returned by <code>getstats</code> (except <var>queueOctets</var> and <var>queueFrames</var>).</dd> 
<dt><code>NGM_SOURCE_GETCLR_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>As <code>getstats</code> but clears the statistics at the same time.</dd> 
<dt><code>NGM_SOURCE_START</code> (<code>start</code>)</dt> 
<dd>This message requires a single <var>uint64_t</var> parameter which is the number of packets to send before stopping. Node starts sending the queued packets out the <var>output</var> hook. The <var>output</var> hook must be connected and node must have interface configured.</dd> 
<dt><code>NGM_SOURCE_STOP</code> (<code>stop</code>)</dt> 
<dd>Stops the node if it is active.</dd> 
<dt><code>NGM_SOURCE_CLR_DATA</code> (<code>clrdata</code>)</dt> 
<dd>Clears the packets queued from the <var>input</var> hook.</dd> 
<dt><code>NGM_SOURCE_SETIFACE</code> (<code>setiface</code>)</dt> 
<dd>This message requires the name of the interface to be configured as an argument.</dd> 
<dt><code>NGM_SOURCE_SETPPS</code> (<code>setpps</code>)</dt> 
<dd>This message requires a single <var>uint32_t</var> parameter which puts upper limit on the amount of packets sent per second.</dd> 
<dt><code>NGM_SOURCE_SET_TIMESTAMP</code> (<code>settimestamp</code>)</dt> 
<dd>This message specifies that a timestamp (in the format of a <var>struct timeval</var>) should be inserted in the transmitted packets. This message requires a structure containing the following fields: <dl> 
<dt><var>offset</var></dt> 
<dd>The offset from the beginning of the packet at which the timestamp is to be inserted.</dd> 
<dt><var>flags</var></dt> 
<dd>Set to 1 to enable the timestamp.</dd> </dl> </dd> 
<dt><code>NGM_SOURCE_GET_TIMESTAMP</code> (<code>gettimestamp</code>)</dt> 
<dd>Returns the current timestamp settings in the form of the structure described above.</dd> 
<dt><code>NGM_SOURCE_SET_COUNTER</code> (<code>setcounter</code>)</dt> 
<dd>This message specifies that a counter should be embedded in transmitted packets. Up to four counters may be independently configured. This message requires a structure containing the following fields: <dl> 
<dt><var>offset</var></dt> 
<dd>The offset from the beginning of the packet at which the counter is to be inserted.</dd> 
<dt><var>flags</var></dt> 
<dd>Set to 1 to enable the counter.</dd> 
<dt><var>width</var></dt> 
<dd>The byte width of the counter. It may be 1, 2, or 4.</dd> 
<dt><var>next_val</var></dt> 
<dd>The value for the next insertion of the counter.</dd> 
<dt><var>min_val</var></dt> 
<dd>The minimum value to be used by the counter.</dd> 
<dt><var>max_val</var></dt> 
<dd>The maximum value to be used by the counter.</dd> 
<dt><var>increment</var></dt> 
<dd>The value to be added to the counter after each insertion. It may be negative.</dd> 
<dt><var>index</var></dt> 
<dd>The counter to be configured, from 0 to 3.</dd> </dl> </dd> 
<dt><code>NGM_SOURCE_GET_COUNTER</code> (<code>getcounter</code>)</dt> 
<dd>This message requires a single <var>uint8_t</var> parameter which specifies the counter to query. Returns the current counter settings in the form of the structure described above.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, when all hooks have been disconnected, or when the <var>output</var> hook has been disconnected.</p> <h2>EXAMPLES</h2>
<p>Attach the node to an ng_ether(4) node for an interface. If <code>ng_ether</code> is not already loaded you will need to do so. For example, these commands load the <code>ng_ether</code> module and attach the <var>output</var> hook of a new <code>source</code> node to <var>orphans</var> hook of the <code>bge0:</code> <code>ng_ether</code> node.</p> <pre>kldload ng_ether
ngctl mkpeer bge0: source orphans output</pre> <p>At this point the new node can be referred to as “<code>bge0:orphans</code>”. The node can be given its own name like this:</p>

<p><code>ngctl name bge0:orphans src0</code></p>
<p>After which it can be referred to as “<code>src0:</code>”.</p>
<p>Once created, packets can be sent to the node as raw binary data. Each packet must be delivered in a separate netgraph message.</p>
<p>The following example uses a short Perl script to convert the hex representation of an ICMP packet to binary and deliver it to the <code>source</code> node's <var>input</var> hook via nghook(8):</p> <pre>perl -pe 's/(..)[ \t\n]*/chr(hex($1))/ge' &lt;&lt;EOF | nghook src0: input
ff ff ff ff ff ff 00 00 00 00 00 00 08 00 45 00
00 54 cb 13 00 00 40 01 b9 87 c0 a8 2b 65 0a 00
00 01 08 00 f8 d0 c9 76 00 00 45 37 01 73 00 01
04 0a 08 09 0a 0b 0c 0d 0e 0f 10 11 12 13 14 15
16 17 18 19 1a 1b 1c 1d 1e 1f 20 21 22 23 24 25
26 27 28 29 2a 2b 2c 2d 2e 2f 30 31 32 33 34 35
36 37
EOF</pre> <p>To check that the node has queued these packets you can get the node statistics:</p> <pre>ngctl msg bge0:orphans getstats
Args:   { queueOctets=64 queueFrames=1 }</pre> <p>Send as many packets as required out the <var>output</var> hook:</p>

<p><code>ngctl msg bge0:orphans start 16</code></p>
<p>Either wait for them to be sent (periodically fetching stats if desired) or send the stop message:</p>

<p><code>ngctl msg bge0:orphans stop</code></p>
<p>Check the statistics (here we use <code>getclrstats</code> to also clear the statistics):</p> <pre>ngctl msg bge0:orphans getclrstats
Args:   { outOctets=1024 outFrames=16 queueOctets=64 queueFrames=1
startTime={ tv_sec=1035305880 tv_usec=758036 } endTime={ tv_sec=1035305880
tv_usec=759041 } elapsedTime={ tv_usec=1005 } }</pre> <p>The times are from <var>struct timeval</var>s, the <var>tv_sec</var> field is seconds since the Epoch and can be converted into a date string via TCL's [clock format] or via the <a href="/docs/linux/man/1-date/">date</a>(1) command:</p> <pre>date -r 1035305880
Tue Oct 22 12:58:00 EDT 2002</pre> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_echo(4), ng_hole(4), ng_tee(4), ngctl(8), nghook(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_source</code> node type was implemented in FreeBSD 4.8.</p> <h2>AUTHORS</h2>
<p>Dave Chapeskie</p>
