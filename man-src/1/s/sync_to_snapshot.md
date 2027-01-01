---
title: "sync_to_snapshot(1)"
name: "sync_to_snapshot"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sync_to_snapshot/"
description: "sync_to_snapshot – Rsync files to Amazon EC2"
---

<p>sync_to_snapshot – Rsync files to Amazon EC2</p> <h2>SYNOPSIS</h2>
<p>sync_to_snapshot Rsync the indicated files and directories to Amazon EC2 and store in a named EBS snapshot. Snapshot will be incrementally updated if it already exists. The Version tag will be updated.</p><p>This will use the default EC2 endpoint URL unless environment variable EC2_URL is set.</p><h2>OPTIONS</h2>
<dl> 
<dt>snapshot</dt> 
<dd>Snapshot name (required)</dd> 
<dt>access_key</dt> 
<dd>EC2 access key</dd> 
<dt>secret_key</dt> 
<dd>EC2 secret key</dd> 
<dt>image</dt> 
<dd>Server AMI ID (defaults to ami-ccf405a5, Ubuntu Maverick 32bit)</dd> 
<dt>type</dt> 
<dd>Server type (defaults to m1.small)</dd> 
<dt>username</dt> 
<dd>Username for logging into instance (&quot;ubuntu&quot;)</dd> 
<dt>filesystem</dt> 
<dd>Type of filesystem to create (bfs,cramfs,ext*,minix,ntfs,vfat,msdos).</dd>
</dl>
<p>Anything with a /sbin/mkfs.* executable on the server side will work. Defaults to ext4.</p> <h2>AUTHOR</h2>
<p>Man page: Olivier Sallou &lt;osallou@debian.org&gt;</p>
