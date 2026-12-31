---
title: "exportfs(8)"
name: "exportfs"
section: "8"
letter: "e"
url: "/docs/linux/man/8-exportfs/"
description: "exportfs – maintain table of exported NFS file systems"
---

<p>exportfs – maintain table of exported NFS file systems</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/exportfs [-avi] [-o options,..] [client:/path ..]
/usr/sbin/exportfs -r [-v]
/usr/sbin/exportfs [-av] -u [client:/path ..]
/usr/sbin/exportfs [-v]
/usr/sbin/exportfs -f
/usr/sbin/exportfs -s</code></pre><h2>DESCRIPTION</h2>
<p>An NFS server maintains a table of local physical file systems that are accessible to NFS clients. Each file system in this table is referred to as an <i>exported file system</i>, or <i>export</i>, for short.</p>
<p>The <b>exportfs</b> command maintains the current table of exports for the NFS server. The master export table is kept in a file named <i>/var/lib/nfs/etab</i>. This file is read by <b>rpc.mountd</b> when a client sends an NFS MOUNT request.</p>
<p>Normally the master export table is initialized with the contents of <i>/etc/exports</i> and files under <i>/etc/exports.d</i> by invoking <b>exportfs -a</b>. However, a system administrator can choose to add or delete exports without modifying <i>/etc/exports</i> or files under <i>/etc/exports.d</i> by using the <b>exportfs</b> command.</p>
<p><b>exportfs</b> does not communicate with the kernel directly. It writes export information to <i>/var/lib/nfs/etab</i> and relies on its partner programs <b>rpc.mountd</b> and <b>nfsv4.exportd</b> to manage kernel communication. These daemons work in one of two modes: a netlink mode and a <i>/proc</i> mode.</p>
<p>In the netlink mode, available on sufficiently recent kernels, <b>rpc.mountd</b> (or <b>nfsv4.exportd</b>) communicates with the kernel via generic netlink sockets. The kernel sends multicast notifications when cache entries need to be resolved, and the daemon responds with the appropriate export information. Cache flushing (via <b>exportfs -f</b>) is also performed over netlink. This mode can be disabled with the <b>-L</b> option.</p>
<p>In the <i>/proc</i> mode, used when netlink is unavailable, <b>rpc.mountd</b> manages kernel requests for information about exports via the <i>/proc/net/rpc</i> channel files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d kind or --debug kind</b></dt> 
<dd>Turn on debugging. Valid kinds are: all, auth, call, general and parse. Debugging can also be turned on by setting <b>debug=</b> in the <b>[exportfs]</b> section of <i>/etc/nfs.conf</i>.  </dd> 
<dt><b>-a</b></dt> 
<dd>Export or unexport all directories.</dd> 
<dt><b>-o </b><i>options,...</i></dt> 
<dd>Specify a list of export options in the same manner as in <b><a href="/docs/linux/man/5-exports/">exports</a></b>(5).</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore the <i>/etc/exports</i> file and files under <i>/etc/exports.d</i> directory. Only default options and options given on the command line are used.</dd> 
<dt><b>-r</b></dt> 
<dd>Reexport all directories, synchronizing <i>/var/lib/nfs/etab</i> with <i>/etc/exports</i> and files under <i>/etc/exports.d</i>. This option removes entries in <i>/var/lib/nfs/etab</i> which have been deleted from <i>/etc/exports</i> or files under <i>/etc/exports.d</i>, and removes any entries from the kernel export table which are no longer valid.</dd> 
<dt><b>-u</b></dt> 
<dd>Unexport one or more directories.</dd> 
<dt><b>-f</b></dt> 
<dd>If <i>/proc/fs/nfsd</i> or <i>/proc/fs/nfs</i> is mounted, flush everything out of the kernel's export table. Fresh entries for active clients are added to the kernel's export table by <b>rpc.mountd</b> when they make their next NFS mount request.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose. When exporting or unexporting, show what's going on. When displaying the current export list, also display the list of export options.</dd> 
<dt><b>-s</b></dt> 
<dd>Display the current export list suitable for /etc/exports.</dd> 
<dt><b>-L</b></dt> 
<dd>Disable the use of netlink for kernel communication and force the use of the legacy <i>/proc</i> interfaces for cache flushing and export validation.  </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The <b>[exportfs]</b> section of the <i>/etc/nfs.conf</i> configuration file can contain a <b>debug</b> value, which can be one or more from the list <b>general</b>, <b>call</b>, <b>auth</b>, <b>parse</b>, <b>all</b>. When a list is given, the members should be comma-separated.</p>
<p><b>exportfs</b> will also recognize the <b>state-directory-path</b> and <b>no-netlink</b> values from both the <b>[mountd]</b> section and the <b>[exportd]</b> section. When <b>no-netlink</b> is set, <b>exportfs</b> will skip the netlink probe and use the legacy <i>/proc</i> interfaces for cache flushing and export validation</p>
 <h2>DISCUSSION</h2> <h3>Exporting Directories</h3>
<p>The first synopsis shows how to invoke <b>exportfs</b> when adding new entries to the export table. When using <b>exportfs -a</b>, all exports listed in <i>/etc/exports</i> and files under <i>/etc/exports.d</i> are added to <i>/var/lib/nfs/etab</i>. The kernel's export table is also updated as needed.</p>
<p>The <i>host:/path</i> argument specifies a local directory to export, along with the client or clients who are permitted to access it. See <b><a href="/docs/linux/man/5-exports/">exports</a>(5)</b> for a description of supported options and access list formats.</p>
<p>IPv6 presentation addresses contain colons, which are already used to separate the &quot;host&quot; and &quot;path&quot; command line arguments. When specifying a client using a raw IPv6 address, enclose the address in square brackets. For IPv6 network addresses, place the prefix just after the closing bracket.</p>
<p>To export a directory to the world, simply specify <i>:/path</i>.</p>
<p>The export options for a particular host/directory pair derive from several sources. The default export options are <b>sync,ro,root_squash,wdelay</b>. These can be overridden by entries in <i>/etc/exports</i> or files under <i>/etc/exports.d</i>.</p>
<p>A system administrator may override options from these sources using the <b>-o</b> command-line option on <b>exportfs</b>. This option takes a comma-separated list of options in the same fashion as one would specify them in <i>/etc/exports</i>. In this way <b>exportfs</b> can be used to modify the export options of an already exported directory.</p> <h3>Unexporting Directories</h3>
<p>The third synopsis shows how to unexport a currently exported directory. When using <b>exportfs -ua</b>, all entries listed in <i>/var/lib/nfs/etab</i> are removed from the kernel export tables, and the file is cleared. This effectively shuts down all NFS activity.</p>
<p>To remove an export, specify a <i>host:/path</i> pair. This deletes the specified entry from <i>/var/lib/nfs/etab</i> and removes the corresponding kernel entry (if any).</p> <h3>Dumping the Export Table</h3>
<p>Invoking <b>exportfs</b> without options shows the current list of exported file systems. Adding the <b>-v</b> option causes <b>exportfs</b> to display the export options for each export.</p> <h2>EXAMPLES</h2>
<p>The following adds all directories listed in <i>/etc/exports</i> and files under <i>/etc/exports.d</i> to <i>/var/lib/nfs/etab</i> and pushes the resulting export entries into the kernel:</p>

<pre><b># exportfs -a</b></pre>
<p>To export the <i>/usr/tmp</i> directory to host <b>django</b>, allowing insecure file locking requests from clients:</p>

<pre><b># exportfs -o insecure_locks django:/usr/tmp</b></pre>
<p>To unexport the <i>/usr/tmp</i> directory:</p>

<pre><b># exportfs -u django:/usr/tmp</b></pre>
<p>To unexport all exports listed in <i>/etc/exports</i> and files under <i>/etc/exports.d</i>:</p>

<pre><b># exportfs -au</b></pre>
<p>To export the <i>/usr/tmp</i> directory to IPv6 link-local clients:</p>

<pre><b># exportfs [fe80::]/64:/usr/tmp</b></pre> <h2>USAGE NOTES</h2>
<p>Exporting to IP networks or DNS and NIS domains does not enable clients from these groups to access NFS immediately. Rather, these sorts of exports are hints to <b>rpc.mountd</b>(8) to grant any mount requests from these clients. This is usually not a problem, because any existing mounts are preserved in <i>rmtab</i> across reboots.</p>
<p>When unexporting a network or domain entry, any current exports to members of this group will be checked against the remaining valid exports and if they themselves are no longer valid they will be removed.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/exports</i></dt> 
<dd>input file listing exports, export options, and access control lists</dd> 
<dt><i>/etc/exports.d</i></dt> 
<dd>directory where extra input files are stored. <b>Note:</b> only files that end with <i>.exports</i> are used.</dd> 
<dt><i>/var/lib/nfs/etab</i></dt> 
<dd>master table of exports</dd> 
<dt><i>/var/lib/nfs/rmtab</i></dt> 
<dd>table of clients accessing server's exports</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-exports/">exports</a></b>(5), <b><a href="/docs/linux/man/5-nfs-conf/">nfs.conf</a></b>(5), <b>rpc.mountd</b>(8), <b>exportd</b>(8), <b><a href="/docs/linux/man/5-netgroup/">netgroup</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Olaf Kirch &lt;okir@monad.swb.de&gt; <br/> Neil Brown &lt;neilb@cse.unsw.edu.au&gt;</p>
