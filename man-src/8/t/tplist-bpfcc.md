---
title: "tplist-bpfcc(8)"
name: "tplist-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tplist-bpfcc/"
description: "tplist – Display kernel tracepoints or USDT probes and their formats."
---

<p>tplist – Display kernel tracepoints or USDT probes and their formats.</p> <h2>SYNOPSIS</h2>
<pre><code>tplist [-p PID] [-l LIB] [-v] [filter]</code></pre><h2>DESCRIPTION</h2>
<p>tplist lists all kernel tracepoints, and can optionally print out the tracepoint format; namely, the variables that you can trace when the tracepoint is hit. tplist can also list USDT probes embedded in a specific library or executable, and can list USDT probes for all the libraries loaded by a specific process. These features are usually used in conjunction with the argdist and/or trace tools.</p>
<p>On a typical system, accessing the tracepoint list and format requires root. However, accessing USDT probes does not require root.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-p PID</dt> 
<dd>Display the USDT probes from all the libraries loaded by the specified process.</dd> 
<dt>-l LIB</dt> 
<dd>Display the USDT probes from the specified library or executable. If the librar or executable can be found in the standard paths, a full path is not required.</dd> 
<dt>-v</dt> 
<dd>Increase the verbosity level. Can be used to display the variables, locations, and arguments of tracepoints and USDT probes.</dd> 
<dt>[filter]</dt> 
<dd>A wildcard expression that specifies which tracepoints or probes to print. For example, block:* will print all block tracepoints (block:block_rq_complete, etc.). Regular expressions are not supported.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Print all kernel tracepoints:</dt> 
<dd># <b>tplist</b></dd> 
<dt>Print all net tracepoints with their format:</dt> 
<dd># <b>tplist -v 'net:*'</b></dd> 
<dt>Print all USDT probes in libpthread:</dt> 
<dd>$ <b>tplist -l pthread</b></dd> 
<dt>Print all USDT probes in process 4717 from the libc provider:</dt> 
<dd>$ <b>tplist -p 4717 'libc:*'</b></dd> 
<dt>Print all the USDT probes in the node executable:</dt> 
<dd>$ <b>tplist -l node</b></dd>
</dl> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p>
