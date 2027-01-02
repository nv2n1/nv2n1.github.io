---
title: "diod.conf(5)"
name: "diod-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-diod-conf/"
description: "diod.conf – distributed I/O daemon configuration file"
---

<p>diod.conf – distributed I/O daemon configuration file</p> <h2>DESCRIPTION</h2>
<p>The diod.conf file is actually a LUA script. Internal config defaults are overridden by settings in the file, and some of those values can in turn be overridden on the command line.</p>
<p>Config settings take the form of LUA global variables which are read out after the config file is executed. Therefore, the values of said variables can either be statically assigned or computed. The variables are described below.</p> <h2>CONFIG VARIABLES</h2>
<dl> 
<dt><i>listen = { &quot;IP:PORT&quot; [,&quot;IP:PORT&quot;,...] }</i></dt> 
<dd>List the interfaces and ports that <b>diod</b> should listen on. The default is &quot;0.0.0.0:564&quot;.</dd> 
<dt><i>exports = { &quot;/path&quot; [, &quot;/path&quot;, ...] }</i></dt> 
<dd>List the file systems that clients will be allowed to mount. All paths should be fully qualified. The exports table can include two types of element: a string element (as above), or an alternate table element form <i>{ path=&quot;/path&quot;, opts=&quot;ro&quot; }</i>. In the alternate form, the (optional) opts attribute is a comma-separated list of export options, as described below in EXPORT OPTIONS. The two table element forms can be mixed in the exports table. Note that although <b>diod</b> will not traverse file system boundaries for a given mount due to inode uniqueness constraints, subdirectories of a file system can be separately exported.</dd> 
<dt><i>exportall = 1</i></dt> 
<dd>Export all file systems listed in /proc/mounts. If new file systems are mounted after <b>diod</b> has started, they will become immediately mountable. If there is a duplicate entry for a file system in the <i>exports</i> list, any options listed in the exports entry will apply.</dd> 
<dt><i>exportopts = &quot;opt,opt,...&quot;</i></dt> 
<dd>Establish a default set of export options. These are overridden, not appended to, by opts attributes in an &quot;exports&quot; entry.</dd> 
<dt><i>nwthreads = INTEGER</i></dt> 
<dd>Sets the (fixed) number of worker threads created to handle 9P requests for a unique aname. The default is 16 per aname.</dd> 
<dt><i>auth_required = 0</i></dt> 
<dd>Allow clients to connect without authentication, i.e. without a valid MUNGE credential.</dd> 
<dt><i>userdb = 0</i></dt> 
<dd>This option disables password/group lookups. It allows any uid to attach and assumes gid=uid, and supplementary groups contain only the primary gid.</dd> 
<dt><i>allsquash = 1</i></dt> 
<dd>Remap all users to &quot;nobody&quot;. The attaching user need not be present in the password file.</dd> 
<dt><i>squashuser = &quot;nobody&quot;</i></dt> 
<dd>Change the squash user from the default of nobody. The squash user must be present in the password file.</dd> 
<dt><i>logdest = &quot;DEST&quot;</i></dt> 
<dd>Set the destination for logging. <i>DEST</i> is in the form of <i>syslog:facility:level</i> or <i>filename</i>. The default is <i>syslog:daemon:err</i>.</dd> 
<dt><i>statfs_passthru = 1</i></dt> 
<dd>This option configures statfs to return the host file system's type rather than V9FS_MAGIC. The default is 0 (return V9FS_MAGIC).</dd>
</dl> <h2>EXPORT OPTIONS</h2>
<p>The following export options are defined:</p>
<dl> 
<dt><i>ro</i></dt> 
<dd>Export the file system read-only.</dd> 
<dt><i>suppress</i></dt> 
<dd>Exclude this file system from exports. Useful following <i>exportall = 1</i>.</dd> 
<dt><i>sharefd</i></dt> 
<dd>Allow limited server-side file descriptor sharing for files opened O_RDONLY by the same user.</dd> 
<dt><i>privport</i></dt> 
<dd>Reject attach request unless client is bound to a port in the privileged port range (512-1023). The <b>diodcat</b> utility has a <i>--privport</i> option which, when run as root, binds to a privileged socket before connecting. This provides limited additional security, especially in open networks, as it is vulnerable to IP spoofing attacks.</dd> 
<dt><i>noauth</i></dt> 
<dd>Allow attach to succeed without authentication.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>--
-- example diod.conf
--
listen = { &quot;0.0.0.0:10002&quot; }
exports = {
	&quot;/home&quot;,
	&quot;/usr/global&quot;,
	{ path=&quot;ctl&quot;, opts=&quot;ro,noauth&quot; },
	{ path=&quot;/usr/local&quot;, opts=&quot;ro&quot; },
}
nwthreads = 8</pre> <h2>FILES</h2>
<p>/etc/diod.conf</p> <h2>SEE ALSO</h2>
<p>lua (1), diod (8), openlog (3)</p>
<p>http://www.lua.org/</p>
