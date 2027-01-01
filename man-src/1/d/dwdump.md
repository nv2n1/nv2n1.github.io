---
title: "dwdump(1)"
name: "dwdump"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dwdump/"
description: "dwdump – dump kernel dropped packets to a file"
---

<p>dwdump – dump kernel dropped packets to a file</p> <h2>SYNOPSIS</h2>
<pre><code>dwdump [ OPTIONS ]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b>,<b> --write </b><i>FILE</i></dt> 
<dd>Dump packets to provided file in pcap format. Defaults to standard output.  </dd> 
<dt><b>-t</b>,<b> --trunc </b><i>LENGTH</i></dt> 
<dd>Ask the kernel to truncate packets to provided length. Defaults to no truncation.  </dd> 
<dt><b>-q</b>,<b> --query</b></dt> 
<dd>Query the kernel for current configuration and exit.  </dd> 
<dt><b>-l</b>,<b> --limit </b><i>LIMIT</i></dt> 
<dd>Ask the kernel to set the per-CPU packet queue limit to provided limit. Defaults to 1,000 packets.  </dd> 
<dt><b>-p</b>,<b> --passive</b></dt> 
<dd>Only listen on notified packets with no configuration. This is useful if the kernel is already monitoring dropped packets and you only want to open another listening socket.  </dd> 
<dt><b>-s</b>,<b> --stats</b></dt> 
<dd>Query the kernel for statistics and exit.  </dd> 
<dt><b>-b</b>,<b> --bufsize </b><i>SIZE</i></dt> 
<dd>Set the socket's receive buffer to provided size. Defaults to 1MB.  </dd> 
<dt><b>-o</b>,<b> --origin </b>{ <b>sw</b> | <b>hw</b> }</dt> 
<dd>Ask the kernel to only monitor software or hardware originated drops. Defaults to both. See <b><a href="/docs/linux/man/8-devlink-trap/">devlink-trap</a></b>(8) for details on how to get hardware originated drops to the kernel.  </dd> 
<dt><b>-e</b>,<b> --exit</b></dt> 
<dd>Ask the kernel to stop monitoring and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>dwdump -w drops.pcap</p>
<p>Dump dropped packets to a file.</p>
<p>dwdump | tshark -V -r -</p>
<p>Pipe dropped packets to Wireshark.</p>
<p>dwdump -o sw -w drops.pcap</p>
<p>Only monitor software originated drops.</p>
<p>dwdump -q</p>
<p>Query current configuration from the kernel and exit.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dropwatch/">dropwatch</a></b>(1), <b><a href="/docs/linux/man/8-devlink-trap/">devlink-trap</a></b>(8), <b><a href="/docs/linux/man/1-tshark/">tshark</a></b>(1),</p>
