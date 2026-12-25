---
title: "nfsiostat(8)"
name: "nfsiostat"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfsiostat/"
description: "nfsiostat – Emulate iostat for NFS mount points using /proc/self/mountstats"
---

<p>nfsiostat – Emulate iostat for NFS mount points using /proc/self/mountstats</p> <h2>SYNOPSIS</h2>
<pre><code>nfsiostat [[&lt;interval&gt;]
    [&lt;count&gt;]]
    [&lt;options&gt;][&lt;mount_point&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nfsiostat</b> command displays NFS client per-mount statistics.</p>
<dl> 
<dt>&lt;interval&gt;</dt> 
<dd>specifies the amount of time in seconds between each report. The first report contains statistics for the time since each file system was mounted. Each subsequent report contains statistics collected during the interval since the previous report.</dd> 
<dt>&lt;count&gt;</dt> 
<dd>If the <i>&lt;count&gt;</i> parameter is specified, the value of <i>&lt;count&gt;</i> determines the number of reports generated at <i>&lt;interval&gt;</i> seconds apart. if the interval parameter is specified without the <i>&lt;count&gt;</i> parameter, the command generates reports continuously.</dd> 
<dt>&lt;options&gt;</dt> 
<dd>Define below</dd> 
<dt>&lt;mount_point&gt;</dt> 
<dd>If one or more <i>&lt;mount point&gt;</i> names are specified, statistics for only these mount points will be displayed. Otherwise, all NFS mount points on the client are listed.</dd> 
<dt>The meaning of each column of <b>nfsiostat</b>'s output is the following:</dt> 

</dl>
<p>- <b>op/s</b></p><p>This is the number of operations per second.</p> <p>- <b>rpc bklog</b></p><p>This is the length of the backlog queue.</p><p>- <b>kB/s</b></p><p>This is the number of kB written/read per second.</p><p>- <b>kB/op</b></p><p>This is the number of kB written/read per each operation.</p><p>- <b>retrans</b></p><p>This is the number of retransmissions.</p><p>- <b>avg RTT (ms)</b></p><p>This is the duration from the time that client's kernel sends the RPC request until the time it receives the reply.</p><p>- <b>avg exe (ms)</b></p><p>This is the duration from the time that NFS client does the RPC request to its kernel until the RPC request is completed, this includes the RTT time above.</p><p>- <b>avg queue (ms)</b></p><p>This is the duration from the time the NFS client created the RPC request task to the time the request is transmitted.</p><p>- <b>errors</b></p><p>This is the number of operations that completed with an error status (status &lt; 0). This count is only available on kernels with RPC iostats version 1.1 or above.</p> <dl> 
<dt>Note that if an interval is used as argument to <b>nfsiostat</b>, then the difference from previous interval will be displayed, otherwise the results will be from the time that the share was mounted.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a or --attr</b></dt> 
<dd>displays statistics related to the attribute cache</dd> 
<dt><b>-d or --dir</b></dt> 
<dd>displays statistics related to directory operations</dd> 
<dt><b>-h or --help</b></dt> 
<dd>shows help message and exit</dd> 
<dt><b>-l LIST or --list=LIST </b></dt> 
<dd>only print stats for first LIST mount points</dd> 
<dt><b>-p or --page</b></dt> 
<dd>displays statistics related to the page cache</dd> 
<dt><b>-s or --sort</b></dt> 
<dd>Sort NFS mount points by ops/second</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/proc/self/mountstats</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>iostat</b>(8), <b><a href="/docs/linux/man/8-mountstats/">mountstats</a></b>(8), <b><a href="/docs/linux/man/8-nfsstat/">nfsstat</a>(8)</b></p> <h2>AUTHOR</h2>
<p>Chuck Lever &lt;chuck.lever@oracle.com&gt;</p>
