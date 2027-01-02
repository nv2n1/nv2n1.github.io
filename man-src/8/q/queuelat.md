---
title: "queuelat(8)"
name: "queuelat"
section: "8"
letter: "q"
url: "/docs/linux/man/8-queuelat/"
description: "queuelat – Queue latency test program"
---

<p># SPDX-License-Identifier: GPL-2.0-or-later</p><h2>NAME</h2>
<p>queuelat - Queue latency test program</p> <h2>SYNOPSIS</h2>
<pre><code>queuelat [-c|--cycles N] [-f|--freq F] [-h|--help] [-m|--max-len LEN] [-p|--packets F] [-q|--queue-len N] [-t|--timeout TIME]</code></pre><h2>DESCRIPTION</h2>
<p>queuelat simulates a network queue checking for latency violations in packet processing.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-c, --cycles=N</b></dt> 
<dd>Estimated number of cycles it takes to process one packet. This value should come from the envisioned packet forwarding application being simulated.</dd> 
<dt><b>-f, --freq=F</b></dt> 
<dd>TSC frequency in MHz.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show help</dd> 
<dt><b>-m, --max-len=N</b></dt> 
<dd>Maximum allowed latency, in nanoseconds. If latency to process any packet exceeds this value, the program quits, writing a message to the trace buffer.</dd> 
<dt><b>-p, --packets=F</b></dt> 
<dd>Million packets per second that arrive for processing.</dd> 
<dt><b>-q, --queue-len=N</b></dt> 
<dd>Minimum queue length to print in the trace</dd> 
<dt><b>-t, --timeout=TIME</b></dt> 
<dd>Timeout in seconds to quit the program.  </dd>
</dl> <h2>AUTHOR</h2>
<p>queuelat was written by Marcelo Tosatti &lt;mtosatti@redhat.com&gt;</p>
