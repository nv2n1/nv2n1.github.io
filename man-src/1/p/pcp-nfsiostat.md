---
title: "pcp-nfsiostat(1)"
name: "pcp-nfsiostat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-nfsiostat/"
description: "pcp-nfsiostat – Emulate iostat for NFS mount points using /proc/self/mountstats"
---

<p><b>pcp-nfsiostat</b> - Emulate iostat for NFS mount points using /proc/self/mountstats</p>
 <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] nfsiostat [-a archive] [-S start] [-T finish] [-O origin] [-s samples] [-t interval] [-Z --timezone] [-h --host] [-z --hostzone] [-V Version]</code></pre><h2>DESCRIPTION</h2>
<p>The<b> pcp-nfsiostat </b>command reports client-side<b> Network File System (NFS) </b>I/O statistics for each mounted NFS filesystem. For every NFS mountpoint, the output consists of a summary section followed by detailed read and write statistics blocks. These statistics include operation rates, data throughput, latency, retransmissions, queueing delays, and error counts. By default,<b> pcp-nfsiostat </b>monitors NFS mountpoints on the local host and reports live metrics collected via the <b> PCP NFS PMDA</b> , or from an alternative host if specified. When an archive is specified, historical metrics are reported instead.</p>
 <h2>OUTPUT FORMAT</h2>
<p>Statistics are reported per mounted NFS filesystem using the following layout:</p>

<pre>server:/export mounted on /mount/point:
           ops/s       rpc bklog
           0.017           0.000
read:              ops/s   kB/s   kB/op   retrans   avg RTT (ms)   avg exe (ms)   avg queue (ms)   errors
                   ...
write:             ops/s   kB/s   kB/op   retrans   avg RTT (ms)   avg exe (ms)   avg queue (ms)   errors
                   ...</pre>
 <h2>FIELD DESCRIPTIONS</h2>
<dl> 
<dt><b>ops/s</b></dt> 
<dd>Number of NFS operations performed per second.  </dd> 
<dt><b>rpc bklog</b></dt> 
<dd>Average number of RPC requests waiting to be transmitted.  </dd> 
<dt><b>kB/s</b></dt> 
<dd>Kilobytes transferred per second.  </dd> 
<dt><b>kB/op</b></dt> 
<dd>Average number of kilobytes transferred per operation.  </dd> 
<dt><b>retrans</b></dt> 
<dd>Number of RPC retransmissions and the retransmission percentage.  </dd> 
<dt><b>avg RTT (ms)</b></dt> 
<dd>Average round-trip time in milliseconds for RPC requests.  </dd> 
<dt><b>avg exe (ms)</b></dt> 
<dd>Average execution time in milliseconds spent servicing requests on the server.  </dd> 
<dt><b>avg queue (ms)</b></dt> 
<dd>Average time in milliseconds spent waiting in the RPC transmission queue.  </dd> 
<dt><b>errors</b></dt> 
<dd>Number of failed operations and failure percentage.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--archive</b> <b><i></i></b><i>archive</i></dt> 
<dd>Fetch NFS I/O statistics from the specified PCP archive.  </dd> 
<dt><b>-s</b>, <b>--samples</b> <b><i></i></b><i>samples</i></dt> 
<dd>Number of samples to collect before exiting.  </dd> 
<dt><b>-t</b>, <b>--interval</b> <b><i></i></b><i>interval</i></dt> 
<dd>Set the interval between two samples. The default is one second.  </dd> 
<dt><b>-S</b>, <b>--start</b> <b><i></i></b><i>start</i></dt> 
<dd>Set the start of the time window when replaying an archive.  </dd> 
<dt><b>-T</b>, <b>--finish</b> <b><i></i></b><i>finish</i></dt> 
<dd>Set the end of the time window when replaying an archive.  </dd> 
<dt><b>-O</b>, <b>--origin</b> <b><i></i></b><i>origin</i></dt> 
<dd>Set the initial sample time within the time window when replaying an archive.  </dd> 
<dt><b>-h</b>, <b>--host</b> <b><i></i></b><i>host</i></dt> 
<dd>Fetch NFS I/O statistics from the specified host.  </dd> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Set the reporting timezone to the local timezone of the metrics source.  </dd> 
<dt><b>-Z</b>, <b>--timezone</b> <b><i></i></b><i>tz</i></dt> 
<dd>Set the reporting timezone.  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information and exit.  </dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.  </dd>
</dl> <h2>NOTES</h2>
<p><b>pcp-nfsiostat</b> reports client-side NFS statistics collected from the kernel and exposed via the PCP NFS PMDA. The output format and metrics are similar to those reported by the <b><a href="/docs/linux/man/1-nfsiostat/">nfsiostat</a></b>(1) tool from the nfs-utils package.</p>
 <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/1-nfsiostat/">nfsiostat</a></b>(1), <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
