---
title: "nfsstat(8)"
name: "nfsstat"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfsstat/"
description: "nfsstat – list NFS statistics"
---

<p>nfsstat – list NFS statistics</p> <h2>SYNOPSIS</h2>
<pre><code>nfsstat [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nfsstat</b> displays statistics kept about NFS client and server activity.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s, --server</b></dt> 
<dd>Print only server-side statistics. The default is to print both server and client statistics.</dd> 
<dt><b>-c, --client</b></dt> 
<dd>Print only client-side statistics.</dd> 
<dt><b>-n, --nfs</b></dt> 
<dd>Print only NFS statistics. The default is to print both NFS and RPC information.</dd> 
<dt><b>-2</b></dt> 
<dd>Print only NFS v2 statistics. The default is to only print information about the versions of <b>NFS</b> that have non-zero counts.</dd> 
<dt><b>-3</b></dt> 
<dd>Print only NFS v3 statistics. The default is to only print information about the versions of <b>NFS</b> that have non-zero counts.</dd> 
<dt><b>-4</b></dt> 
<dd>Print only NFS v4 statistics. The default is to only print information about the versions of <b>NFS</b> that have non-zero counts.</dd> 
<dt><b>-m, --mounts</b></dt> 
<dd>Print information about each of the mounted <b>NFS</b> file systems. <p>If this option is used, all other options are ignored.</p> </dd> 
<dt><b>-r, --rpc</b></dt> 
<dd>Print only RPC statistics.</dd> 
<dt><b>-o</b><i> facility</i></dt> 
<dd>Display statistics for the specified facility, which must be one of:</dd>
</dl> <dl> 
<dt><b>nfs</b></dt> 
<dd>NFS protocol information, split up by RPC call.</dd> 
<dt><b>rpc</b></dt> 
<dd>General RPC information.</dd> 
<dt><b>net</b></dt> 
<dd>Network layer statistics, such as the number of received packets, number of TCP connections, etc.</dd> 
<dt><b>fh</b></dt> 
<dd>Usage information on the server's file handle cache, including the total number of lookups, and the number of hits and misses.</dd> 
<dt><b>rc</b></dt> 
<dd>Usage information on the server's request reply cache, including the total number of lookups, and the number of hits and misses.</dd> 
<dt><b>io</b></dt> 
<dd>Usage information on the server's io statistics; bytes read and written.</dd> 
<dt><b>ra</b></dt> 
<dd>Usage information on the server's read ahead cache, including the ra cache size, the depth of ra cache hits, and ra cache misses.</dd> 
<dt><b>all</b></dt> 
<dd>Display all of the above facilities.</dd>
</dl> <dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>This is equivalent to <b>-o all</b>.</dd> 
<dt><b>-l, --list</b></dt> 
<dd>Print information in list form.</dd> 
<dt><b>-S, --since </b><i>file</i></dt> 
<dd>Instead of printing current statistics, <b>nfsstat</b> imports statistics from <i>file</i> and displays the difference between those and the current statistics. Valid input <i>file</i>s may be in the form of <b>/proc/net/rpc/nfs</b> (raw client stats), <b>/proc/net/rpc/nfsd</b> (raw server stats), or saved output from <b>nfsstat</b> itself (client and/or server stats). Any statistics missing from a saved <b>nfsstat</b> output <i>file</i> are treated as zeroes.</dd> 
<dt><b>-Z[interval], --sleep=[interval]</b></dt> 
<dd>Instead of printing current statistics and immediately exiting, <b>nfsstat</b> takes a snapshot of the current statistics and pauses until it receives <b>SIGINT</b> (typically from <b>Ctrl-C</b>), at which point it takes another snapshot and displays the difference between the two. If <i>interval</i> is specified, <b>nfsstat</b> will print the number of <b>NFS</b> calls made since the previous report. Stats will be printed repeatedly every <i>interval</i> seconds.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>nfsstat -o all -234</b></dt> 
<dd>Show all information about all versions of <b>NFS</b>.</dd> 
<dt><b>nfsstat --verbose -234</b></dt> 
<dd>Same as above.</dd> 
<dt><b>nfsstat -o all</b></dt> 
<dd>Show all information about active versions of <b>NFS</b>.</dd> 
<dt><b>nfsstat --nfs --server -3</b></dt> 
<dd>Show statistics for <b>NFS</b> version 3 server.</dd> 
<dt><b>nfsstat -m</b></dt> 
<dd>Show information about mounted <b>NFS</b> filesystems.</dd>
</dl> <h2>DISPLAY</h2>
<p>The <b>Flags</b> output from the <b>-m</b> option is the same as the flags give to the <b>mount</b> command.</p> <h2>FILES</h2>
<dl> 
<dt><b>/proc/net/rpc/nfsd</b></dt> 
<dd><b>procfs</b>-based interface to kernel NFS server statistics.</dd> 
<dt><b>/proc/net/rpc/nfs</b></dt> 
<dd><b>procfs</b>-based interface to kernel NFS client statistics.</dd> 
<dt><b>/proc/mounts</b></dt> 
<dd><b>procfs</b>-based interface to the mounted filesystems.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rpc.nfsd</b>(8). <b><a href="/docs/linux/man/5-nfs/">nfs</a></b>(5).</p> <h2>BUGS</h2>
<p>The default output has been changed. To get the old default output you must run <b>nfsstat --auto -2</b>.</p>
<p>The function of the <b>-v</b> and <b>-a</b> options have changed. The <b>-a</b> option is now reserved for future use. The <b>-v</b> does what the <b>-a</b> option used to do, and the new <b>-[234]</b> options replace the <b>-v</b> option.</p>
<p>The <b>Display</b> section should be more complete.</p>
<p>Further bugs can be found or reported at <b>http://nfs.sf.net/</b>.</p> <h2>AUTHOR</h2>
<p>Olaf Kirch, &lt;okir@suse.de&gt;</p>
