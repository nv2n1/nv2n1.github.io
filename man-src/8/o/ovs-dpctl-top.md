---
title: "ovs-dpctl-top(8)"
name: "ovs-dpctl-top"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovs-dpctl-top/"
description: "ovs-dpctl-top – Top like behavior for ovs-dpctl dump-flows"
---

<p><b>ovs-dpctl-top</b> - Top like behavior for ovs-dpctl dump-flows</p> <h2>SYNOPSIS</h2>
<pre><code>ovs-dpctl-top [-h] [-v] [-f FLOWFILES] [-V] [-s] [--host
    HOST] [-a | --accumulate] [--accumulate-decay ACCUMULATEDECAY] [-d
  DELAY]</code></pre><h2>DESCRIPTION</h2>
<p>This program summarizes <b>ovs-dpctl</b> flow content by aggregating the number of packets, total bytes and occurrence of the following fields:</p>
<dl> 
 
<dd>- Datapath in_port</dd> 
 
<dd>- Ethernet type</dd> 
 
<dd>- Source and destination MAC addresses</dd> 
 
<dd>- IP protocol</dd> 
 
<dd>- Source and destination IPv4 addresses</dd> 
 
<dd>- Source and destination IPv6 addresses</dd> 
 
<dd>- UDP and TCP destination port</dd> 
 
<dd>- Tunnel source and destination addresses</dd>
</dl> <h3>Output shows four values:</h3>
<dl> 
 
<dd>- FIELDS: the flow fields for example in_port(1).</dd> 
 
<dd>- COUNT: the number of lines in the dump-flow output contain the flow field.</dd> 
 
<dd>- PACKETS: the total number of packets containing the flow field.</dd> 
 
<dd>- BYTES: the total number of bytes containing the flow field. If units are not present then values are in bytes.</dd> 
 
<dd>- AVERAGE: the average packets size (BYTES/PACKET).</dd>
</dl> <h3>Top Behavior</h3>
<p>While in top mode, the default behavior, the following single character commands are supported:</p>
<dl> 
 
<dd>a - toggles top in accumulate and live mode. Accumulate mode is described below.</dd> 
 
<dd>s - toggles which column is used to sort content in decreasing order. A DESC title is placed over the column.</dd> 
 
<dd>_ - a space indicating to collect dump-flow content again</dd> 
 
<dd>h - halt output. Any character will restart sampling</dd> 
 
<dd>f - cycle through flow fields</dd> 
 
<dd>q - q for quit.</dd>
</dl> <h3>Accumulate Mode</h3>
<p>There are two supported modes: live and accumulate. The default is live. The parameter <b>--accumulate</b> or the 'a' character in top mode enables the latter. In live mode, recent dump-flow content is presented. Where as accumulate mode keeps track of the prior historical information until the flow is reset not when the flow is purged. Reset flows are determined when the packet count for a flow has decreased from its previous sample. There is one caveat, eventually the system will run out of memory if, after the accumulate-decay period any flows that have not been refreshed are purged. The goal here is to free memory of flows that are not active. Statistics are not decremented. Their purpose is to reflect the overall history of the flow fields.</p> <h3>Debugging Errors</h3>
<p>Parsing errors are counted and displayed in the status line at the beginning of the output. Use the <b>--verbose</b> option with <b>--script to see</b> <b>what output was not parsed, like this:</b></p>
<p>$ ovs-dpctl dump-flows | ovs-dpctl-top <b>--script</b> <b>--verbose</b></p>
<p>Error messages will identify content that failed to parse.</p> <h3>Access Remote Hosts</h3>
<p>The <b>--host</b> must follow the format user@hostname. This script simply calls 'ssh user@Hostname' without checking for login credentials therefore public keys should be installed on the system identified by hostname, such as:</p>
<p>$ ssh-copy-id user@hostname</p>
<p>Consult ssh-copy-id man pages for more details.</p> <h3>Expected usage</h3>
<p>$ ovs-dpctl-top</p>
<p>or to run as a script:</p>
<p>$ ovs-dpctl dump-flows &gt; dump-flows.log</p>
<p>$ ovs-dpctl-top <b>--script</b> <b>--flow-file</b> dump-flows.log</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit.</dd> 
<dt><b>-f</b> FLOWFILES, <b>--flow-file</b> FLOWFILES</dt> 
<dd>file containing flows from ovs-dpctl dump-flow.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>enable debug level verbosity.</dd> 
<dt><b>-s</b>, <b>--script</b></dt> 
<dd>Run from a script (no user interface).</dd> 
<dt><b>--host</b> HOST</dt> 
<dd>Specify a user@host for retrieving flows see Accessing Remote Hosts for more information.</dd> 
<dt><b>-a</b>, <b>--accumulate</b></dt> 
<dd>Accumulate dump-flow content.</dd> 
<dt><b>--accumulate-decay</b> ACCUMULATEDECAY</dt> 
<dd>Decay old accumulated flows. The default is 5 minutes. A value of 0 disables decay.</dd> 
<dt><b>-d</b> DELAY, <b>--delay</b> DELAY</dt> 
<dd>Delay in milliseconds to collect dump-flow content (sample rate).</dd>
</dl>
