---
title: "rpcdebug(8)"
name: "rpcdebug"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpcdebug/"
description: "rpcdebug – set and clear NFS and RPC kernel debug flags"
---

<p>rpcdebug – set and clear NFS and RPC kernel debug flags</p> <h2>SYNOPSIS</h2>
<pre><code>rpcdebug -vh
  
  rpcdebug -m module
  
  rpcdebug -m module -s flags...
  
  rpcdebug -m module -c flags...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rpcdebug</b> command allows an administrator to set and clear the Linux kernel's NFS client and server debug flags. Setting these flags causes the kernel to emit messages to the system log in response to NFS activity; this is typically useful when debugging NFS problems.</p>
<p>The first form in the synopsis can be used to list all available debug flags. The second form shows the currently set debug flags for the given module. The third form sets one or more flags, and the fourth form clears one or more flags.</p>
<p>The value <b>all</b> may be used to set or clear all the flags for the given module.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Clear the given debug flags.</dd> 
<dt><b>-h</b></dt> 
<dd>Print a help message and exit. When combined with the <b>-v</b> option, also prints the available debug flags.</dd> 
<dt><b>-m</b><i> module</i></dt> 
<dd>Specify which module's flags to set or clear. Available modules are:</dd>
</dl> <dl> 
<dt><b>nfsd</b></dt> 
<dd>The NFS server.</dd> 
<dt><b>nfs</b></dt> 
<dd>The NFS client.</dd> 
<dt><b>nlm</b></dt> 
<dd>The Network Lock Manager, in either an NFS client or server.</dd> 
<dt><b>rpc</b></dt> 
<dd>The Remote Procedure Call module, in either an NFS client or server.</dd>
</dl> <dl> 
<dt><b>-s</b></dt> 
<dd>Set the given debug flags.</dd> 
<dt><b>-v</b></dt> 
<dd>Increase the verbosity of <b>rpcdebug</b>'s output.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/proc/sys/sunrpc/{rpc,nfs,nfsd,nlm}_debug</b></dt> 
<dd>procfs-based interface to kernel debug flags.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rpc.nfsd</b>(8), <b><a href="/docs/linux/man/5-nfs/">nfs</a></b>(5), <b>syslogd</b>(8).</p> <h2>BUGS</h2>
<p>Bugs can be found or reported at <b>http://nfs.sf.net/</b>.</p> <h2>AUTHOR</h2>
<p>Program by Olaf Kirch &lt;okir@suse.de&gt; and &lt;frederic.jolly@bull.ext.net&gt;. Manpage by Greg Banks &lt;gnb@melbourne.sgi.com&gt;.</p>
