---
title: "netqtop-bpfcc(8)"
name: "netqtop-bpfcc"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netqtop-bpfcc/"
description: "netqtop – Summarize PPS, BPS, average size of packets and packet counts ordered by packet sizes on each queue of a network interface."
---

<p>netqtop – Summarize PPS, BPS, average size of packets and packet counts ordered by packet sizes on each queue of a network interface.</p> <h2>SYNOPSIS</h2>
<pre><code>netqtop [-n nic] [-i interval] [-t throughput]</code></pre><h2>DESCRIPTION</h2>
<p>netqtop accounts statistics of both transmitted and received packets on each queue of a specified network interface to help developers check if its traffic load is balanced. The result is displayed as a table with columns of PPS, BPS, average size and packet counts in range [0,64), [64, 5120), [512, 2048), [2048, 16K), [16K, 64K). This is printed every given interval (default 1) in seconds.</p>
<p>The tool uses the net:net_dev_start_xmit and net:netif_receive_skb kernel tracepoints. Since it uses tracepoint, the tool only works on Linux 4.7+.</p>
<p>netqtop introduces significant overhead while network traffic is large. See OVERHEAD section below.</p>
 <h2>REQUIREMENTS</h2>
<p>CONFIG_bpf and bcc</p> <h2>OPTIONS</h2>
<dl> 
<dt>-n NIC</dt> 
<dd>Specify the network interface card</dd> 
<dt>-i INTERVAL</dt> 
<dd>Print results every INTERVAL seconds. The default value is 1.</dd> 
<dt>-t THROUGHPUT</dt> 
<dd>Print BPS and PPS of each queue.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Account statistics of eth0 and output every 2 seconds:</dt> 
<dd># <b>netqtop -n eth0 -i 1</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>In performance test, netqtop introduces a overhead up to 30% PPS drop while printing interval is set to 1 second. So be mindful of potential packet drop when using this tool.</p>
<p>It also increases ping-pong latency by about 1 usec.</p> <h2>SOURCE</h2>
<p>This is from bcc</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a netqtop_example.txt file containing example usage, output and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development</p> <h2>AUTHOR</h2>
<p>Yolandajn</p>
