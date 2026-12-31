---
title: "nfsref(8)"
name: "nfsref"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfsref/"
description: "nfsref – manage NFS referrals"
---

<p>nfsref – manage NFS referrals</p> <h2>SYNOPSIS</h2>
<p>nfsref [-?d] [-t type] add pathname server export [ server export ... ]</p><p>nfsref [-?d] [-t type] remove pathname</p><p>nfsref [-?d] [-t type] lookup pathname</p><h2>INTRODUCTION</h2>
<p>NFS version 4 introduces the concept of <i>file system referrals</i> to NFS.</p>
<p>A file system referral is like a symbolic link (or, <i>symlink</i>) to another file system share, typically on another file server. An NFS client, under the server's direction, mounts the referred-to NFS export automatically when an application first accesses it.</p>
<p>NFSv4 referrals can be used to transparently redirect clients to file systems that have been moved elsewhere, or to construct a single file name space across multiple file servers. Because file servers control the shape of the whole file name space, no client configuration is required.</p> <h2>DESCRIPTION</h2>
<p>A <i>junction</i> is a file system object on an NFS server that, when an NFS client encounters it, triggers a referral. Similar to a symlink, a junction contains one or more target locations that the server sends to clients in the form of an NFSv4 referral.</p>
<p>On Linux, an existing directory can be converted to a junction and back atomically and without the loss of the directory contents. When a directory acts as a junction, it's local content is hidden from NFSv4 clients.</p>
<p>The <b><a href="/docs/linux/man/8-nfsref/">nfsref</a></b>(8) command is a simple way to get started managing junctions and their content.</p> <h3>Subcommands</h3>
<p>Valid <b><a href="/docs/linux/man/8-nfsref/">nfsref</a></b>(8) subcommands are:</p>
<dl> 
<dt><b>add</b></dt> 
<dd>Adds junction information to the directory named by <i>pathname</i>. The named directory must already exist, and must not already contain junction information. Regular directory contents are obscured to NFS clients by this operation.</dd> 
 
<dd>A list of one or more file server and export path pairs is also specified on the command line. When creating an NFS basic junction, this list is stored in an extended attribute of the directory.</dd> 
 
<dd>If junction creation is successful, the <b><a href="/docs/linux/man/8-nfsref/">nfsref</a></b>(8) command flushes the kernel's export cache to remove previously cached junction information.</dd> 
<dt><b>remove</b></dt> 
<dd>Removes junction information from the directory named by <i>pathname</i>. The named directory must exist, and must contain junction information. Regular directory contents are made visible to NFS clients again by this operation.</dd> 
 
<dd>If junction deletion is successful, the <b><a href="/docs/linux/man/8-nfsref/">nfsref</a></b>(8) command flushes the kernel's export cache to remove previously cached junction information.</dd> 
<dt><b>lookup</b></dt> 
<dd>Displays junction information stored in the directory named by <i>pathname</i>. The named directory must exist, and must contain junction information.</dd> 
 
<dd>When looking up an NFS basic junction, the junction information in the directory is listed on <i>stdout</i>.</dd>
</dl> <h3>Command line options</h3>
<dl> 
<dt><b>-d, --debug</b></dt> 
<dd>Enables debugging messages during operation.</dd> 
<dt><b>-t, --type=</b><i>junction-type</i><b></b></dt> 
<dd>Specifies the junction type for the operation. Valid values for <i>junction-type</i> are <b>nfs-basic</b> or <b>nfs-fedfs</b>.</dd> 
 
<dd>For the <b>add</b> subcommand, the default value if this option is not specified is <b>nfs-basic</b>. The <b>nfs-fedfs</b> type is not used in this implementation.</dd> 
 
<dd>For the <b>remove</b> and <b>lookup</b> subcommands, the <b>--type</b> option is not required. The <b><a href="/docs/linux/man/8-nfsref/">nfsref</a></b>(8) command operates on whatever junction contents are available.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Suppose you have two file servers, <i>top.example.net</i> and <i>home.example.net</i>. You want all your clients to mount <i>top.example.net:/</i> and then see the files under <i>home.example.net:/</i> automatically in <i>top:/home</i>.</p>
<p>On <i>top.example.net</i>, you might issue this command as root:</p> <p># mkdir /home <br/> # nfsref add /home home.example.net / <br/> Created junction /home.</p>
 <h2>SEE ALSO</h2>
<p>RFC 8881 for a description of the NFS version 4 referral mechanism</p> <h2>AUTHOR</h2>
<p>Chuck Lever &lt;chuck.lever@oracle.com&gt;</p>
