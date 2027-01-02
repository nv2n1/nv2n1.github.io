---
title: "mount.diod(8)"
name: "mount-diod"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mount-diod/"
description: "mount.diod – mount diod file systems"
---

<p>mount.diod – mount diod file systems</p> <h2>SYNOPSIS</h2>
<pre><code>mount.diod [OPTIONS] host[:aname] dir [-o options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mount.diod</b> is the mount utility for the distributed I/O daemon, which is an I/O forwarding service for Linux clusters built upon the Linux <b>9p</b> file system.</p>
<p><b>mount.diod</b> performs two main tasks: 1) connect and authenticate to the <b>diod</b> server, and 2) issue the <i><a href="/docs/linux/man/2-mount/">mount</a>(2)</i> system call with appropriate mount options.</p>
<p>Authentication with the <b>diod</b> server takes place in user space. The connected (and authenticated) file descriptor is passed as a mount option to the kernel <b>9p</b> file system</p>
<p>This command requires root to execute the <i><a href="/docs/linux/man/2-mount/">mount</a>(2)</i> system call.</p>
<p>The <b>9p</b> file system must support the 9P2000.L protocol variant, e.g. kernel 2.6.38 or above.</p>
<p>The <i>host</i> portion of the mount spec may optionally be supplied in hostlist format, e.g. host1,host2,host3:aname or host[1-3]:aname, in which case hosts are tried in order until a successful connection is obtained. Post-connect mount errors are immediately fatal.</p>
<p>If the <i>host</i> portion of the mount spec begins with a forward-slash (/), it refers to the path to a UNIX domain socket.</p> <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt><i>-f, --fake-mount</i></dt> 
<dd>Do everything except the mount system call.</dd> 
<dt><i>-n, --no-mtab</i></dt> 
<dd>Do not update the system mtab.</dd> 
<dt><i>-v, --verbose</i></dt> 
<dd>Set verbose mode.</dd> 
<dt><i>-o, --options opt[,opt,...]</i></dt> 
<dd>Set mount options (see below).</dd>
</dl> <h2>MOUNT OPTIONS</h2>
<p>The following file system specific mount options are handled by <b>mount.diod</b>.</p>
<dl> 
<dt><i>aname=name</i></dt> 
<dd>The aname is the path of the exported file system on the server. It can be specified in the mount spec in <i>host:aname</i> format like NFS, or it can be specified with this option. <b>diod</b> will not allow an attach to an empty aname. <b>diod</b> has a built-in synthetic control file system that can be mounted with aname of <i>ctl</i>. Note that &quot;ctl&quot; must be explicitly exported.</dd> 
<dt><i>uname=name</i></dt> 
<dd>The user name to authenticate to the <b>diod</b> server. The default is <i>uname=root</i>.</dd> 
<dt><i>access=mode</i></dt> 
<dd>Select the access mode. <i>access=user</i> (default) causes the mount to support multiple users, and requires root authentication. <i>access=&lt;uid&gt;</i> restricts access at the client to only the specified user.</dd> 
<dt><i>port=n</i></dt> 
<dd>Connect to the <i>diod</i> server on the specified port. The default is the IANA-assigned 9pfs port 564.</dd> 
<dt><i>trans=name</i></dt> 
<dd>Select a transport. <b>mount.diod</b> only supports <i>trans=fd</i> because of its strategy for authentication.</dd> 
<dt><i>rfdno=n,wfdno=n</i></dt> 
<dd>The file descriptor for reading and writing with <i>trans=fd</i>. If set, <b>mount.diod</b> assumes this file descriptor is already connected to a <b>diod</b> server and ignores <i>host</i> in the device specification, and the <i>port=n</i> option.</dd> 
<dt><i>msize=n</i></dt> 
<dd>The msize is the max 9P packet payload size. The default is 65512 (65536-24)</dd> 
<dt><i>version=name</i></dt> 
<dd>Select 9P protocol version. <b>diod</b> only supports <i>9p2000.L</i>.</dd> 
<dt><i>cache=mode</i></dt> 
<dd>Specify a caching policy. By default, no caches are used. If <i>cache=loose</i>, no attempts are made at consistency. This mode is intended for exclusive, read-only mounts. If <i>cache=fscache</i>, use FS-Cache for a persistent, read-only cache backend.</dd> 
<dt><i>cachetag</i></dt> 
<dd>In the context of <i>cache=fscache</i>, select the cache tag to use for this session. Cache tags for existing cache sessions are listed in /sys/fs/9p/caches.</dd> 
<dt><i>nodevmap</i></dt> 
<dd>Do not map special files. Represent them as normal files. This can be used to share devices/named pipes/sockets between hosts.</dd> 
<dt><i>debug=n</i></dt> 
<dd>Specifies debug level for the kernel 9p module. The debug level is a bitmask. <br/> 0x01 = display verbose error messages <br/> 0x02 = developer debug (DEBUG_CURRENT) <br/> 0x04 = display 9p trace <br/> 0x08 = display VFS trace <br/> 0x10 = display Marshalling debug <br/> 0x20 = display RPC debug <br/> 0x40 = display transport debug <br/> 0x80 = display allocation debug <br/> 0x100 = display protocol message debug <br/> 0x200 = display Fid debug <br/> 0x400 = display packet debug <br/> 0x800 = display fscache tracing debug <br/> The debug level is global, i.e. it applies to all 9P file systems and it remains set after the file system is unmounted. The default is <i>debug=0</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>diod (8)</p>
