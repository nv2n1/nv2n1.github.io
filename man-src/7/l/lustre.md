---
title: "lustre(7)"
name: "lustre"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lustre/"
description: "Lustre"
---

<p>Lustre</p> <h2>SYNOPSIS</h2>
<pre><code>A high-performance file system designed for Linux clusters.</code></pre><h2>DESCRIPTION</h2>
<p><b>Lustre</b> is a high-performance, massively-scalable, POSIX-compliant GPL network file system that runs on the world's largest high-performance compute clusters.</p>
<p>Lustre filesystems are made up of multiple services typically distributed across multiple server nodes. Lustre clients can contact these server nodes over multiple high-speed network fabrics via LNet, the Lustre Network system. Clients then present the filesystem at a mount point to userspace.</p>
<p>A Lustre filesystem is comprised of one or more <i>MDTs</i>, MetaData Targets, which store directory and file meta-information such as file ownership, timestamps, access permissions, etc, and one or more <i>OSTs</i>, Object Storage Targets, which hold each file's data in one or more objects. There is sometimes, but not always, a 1:1 mapping of regular files on a client to OST objects on the server. Each file may have a different mapping of file offset to one or more OST object(s), known as the file layout, that can be managed with the <b><a href="/docs/linux/man/1-lfs-setstripe/">lfs-setstripe</a></b>(1) command.</p>
<p>Lustre and LNet are implemented as a series of Linux kernel modules, for both servers and clients. LNet networks are defined in the modprobe.conf file on all nodes. Lustre is started on the clients and servers using the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) command.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>mkfs.lustre</b>(8)</dt> 
<dd>Format a Linux block device for use as a Lustre server's backend storage (aka target).</dd> 
<dt><b>tunefs.lustre</b>(8)</dt> 
<dd>Modify configuration information on a Lustre target disk.</dd> 
<dt><b>mount.lustre</b>(8)</dt> 
<dd>A helper program for <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) that starts Lustre servers and clients mounts the client filesystem.</dd> 
<dt><b>lctl</b>(8)</dt> 
<dd>A low-level tool for administrators to control Lustre configuration.</dd> 
<dt><b><a href="/docs/linux/man/1-lfs/">lfs</a></b>(1)</dt> 
<dd>A user-level tool to control Lustre-specific information for individual files.</dd>
</dl> <h2>BUGS</h2>
<p>Please report all bugs https://jira.whamcloud.com/</p> <h2>AVAILABILITY</h2>
<p><b>The</b> <b>lustre</b>(7) filesystem packages are available for download at: <br/> https://downloads.whamcloud.com/ and GPL source code is available at: <br/>
</p>
<ul> <li>https://git.whamcloud.com/fs/lustre-release.git</li> <li>https://github.com/lustre/lustre-release</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lfs/">lfs</a></b>(1), <b>lustreapi</b>(7), <b>lnet</b>(7), <b>lctl</b>(8), <b>llobdstat</b>(8), <b>llstat</b>(8), <b>llverdev</b>(8), <b>llog_reader</b>(8), <b>lshowmount</b>(8), <b>lustre_rsync</b>(8), <b>mkfs.lustre</b>(8), <b>mount.lustre</b>(8), <b>tunefs.lustre</b>(8)</p>
