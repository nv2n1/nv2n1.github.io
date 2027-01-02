---
title: "tcpsubnet-bpfcc(8)"
name: "tcpsubnet-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpsubnet-bpfcc/"
description: "tcpsubnet – Summarize and aggregate IPv4 TCP traffic by subnet."
---

<p>tcpsubnet – Summarize and aggregate IPv4 TCP traffic by subnet.</p> <h2>SYNOPSIS</h2>
<pre><code>tcpsubnet [-h] [-v] [-J] [-f FORMAT] [-i INTERVAL] [subnets]</code></pre><h2>DESCRIPTION</h2>
<p>This tool summarizes and aggregates IPv4 TCP sent to the subnets passed in argument and prints to stdout on a fixed interval.</p>
<p>This uses dynamic tracing of kernel TCP send/receive functions, and will need to be updated to match kernel changes.</p>
<p>The traced data is summarized in-kernel using a BPF map to reduce overhead. At very high TCP event rates, the overhead may still be measurable. See the OVERHEAD section for more details.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print USAGE message.</dd> 
<dt>-v</dt> 
<dd>Run in verbose mode. Will output subnet evaluation and the BPF program</dd> 
<dt>-J</dt> 
<dd>Format output in JSON.</dd> 
<dt>-i</dt> 
<dd>Interval between updates, seconds (default 1).</dd> 
<dt>-f</dt> 
<dd>Format output units. Supported values are bkmBKM. When using kmKM the output will be rounded to floor.</dd> 
<dt>subnets</dt> 
<dd>Comma separated list of subnets. Traffic will be categorized in theses subnets. Order matters. (default 127.0.0.1/32,10.0.0.0/8,172.16.0.0/12,192.168.0.0/16,0.0.0.0/0)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize TCP traffic by the default subnets:</dt> 
<dd># <b>tcpsubnet</b></dd> 
<dt>Summarize all TCP traffic:</dt> 
<dd># <b>tcpsubnet 0.0.0.0/0</b></dd> 
<dt>Summarize all TCP traffic and output in JSON and Kb:</dt> 
<dd># <b>tcpsubnet -J -fk 0.0.0.0/0</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>(Standad output) Left hand side column:</dt> 
<dd>Subnet</dd> 
<dt>(Standard output) Right hand side column:</dt> 
<dd>Aggregate traffic in units passed as argument</dd> 
<dt>(JSON output) date</dt> 
<dd>Current date formatted in the system locale</dd> 
<dt>(JSON output) time</dt> 
<dd>Current time formatted in the system locale</dd> 
<dt>(JSON output) entries</dt> 
<dd>Map of subnets to aggregates. Values will be in format passed to -f</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces all tcp_sendmsg function calls in the TCP/IP stack. It summarizes data in-kernel to reduce overhead. A simple iperf test (v2.0.5) with the default values shows a loss of ~5% throughput. On 10 runs without tcpsubnet running the average throughput was 32.42Gb/s, with tcpsubnet enabled it was 31.26Gb/s. This is not meant to be used as a long running service. Use it for troubleshooting or for a controlled interval. As always, try it out in a test environment first.</p>
 <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Rodrigo Manyari</p> <h2>INSPIRATION</h2>
<p>tcptop(8) by Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-netlink/">netlink</a>(7)</p>
