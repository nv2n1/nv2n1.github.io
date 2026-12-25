---
title: "vfs_streams_xattr(8)"
name: "vfs_streams_xattr"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_streams_xattr/"
description: "vfs_streams_xattr – Store alternate data streams in posix xattrs"
---

<p>vfs_streams_xattr – Store alternate data streams in posix xattrs</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = streams_xattr</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_streams_xattr enables storing of NTFS alternate data streams in the file system. As a normal posix file system does not support the concept of multiple data streams per file, the streams_xattr module stores the data in posix extended attributes (xattrs). The name of these attributes by default is user.DosStream.&quot;ADS-NAME&quot;. The prefix &quot;user.DosStream.&quot; can be changed with the module option streams_xattr:prefix, but be aware that this will also expose those ADS over the SMB extended attributes interface.</p>
<p>The file system that is shared with this module enabled must support xattrs.</p>
<p>Please note that most file systems have severe limitations on the size of xattrs. So this module might work for applications like IE that stores small zone information in streams but will fail for applications that store serious amounts of data in ADSs.</p> <h2>OPTIONS</h2>
<p>streams_xattr:prefix = STRING</p>
<p>Name prefix used when storing an ADS in an xattr, defaults to user.DosStream.. Changing this will also expose ADS over the SMB extended attributes interface.</p>
<p>streams_xattr:store_stream_type = [yes|no]</p>
<p>Whether the xattr names for Alternate Data Streams of type &quot;$DATA&quot; are suffixed by the stream type string &quot;:$DATA&quot;. The default is yes.</p>
<p>streams_xattr:max xattrs per stream = NUM</p>
<p>On file systems where the size of a single xattr is more limited than the overall size of xattrs per inode, setting this parameter to a number between 2 and 16 will allow smbd to store larger streams than what fits into a single xattr. For example Linux has a limit of 64kB per xattr, but XFS can store more than that per inode.</p><p>The size of a single xattr is limited by the smb.conf parameter smbd max xattr size</p>
<p>This is limited to 16 xattrs per alternate data stream.</p>
<p>The default value is 1, compatible to the default behaviour before this feature was introduced.</p> <p>streams_xattr:ext_prefix = STRING</p>
<p>Name prefix used when storing overflow xattrs of a stream. It defaults to streams_xattr:prefix with the string &quot;Ext&quot; appended. If streams_xattr:prefix ends in a &quot;.&quot;, &quot;Ext&quot; is inserted before the &quot;.&quot;.</p><p>The overflow xattrs will be named according to a pattern following &quot;user.DosStreamExt.0.ADS-NAME&quot;.</p> <h2>EXAMPLES</h2> <pre>        <i>[share]</i>
	<b>vfs objects = streams_xattr</b></pre> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
