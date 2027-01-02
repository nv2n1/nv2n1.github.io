---
title: "btrfs-extent-same(8)"
name: "btrfs-extent-same"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-extent-same/"
description: "btrfs-extent-same – directly access the FIDEDUPRANGE ioctl"
---

<p>btrfs-extent-same – directly access the FIDEDUPRANGE ioctl</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs-extent-same extent-len file1 offset1 file2 offset2 [...]</code></pre><h2>DESCRIPTION</h2>
<p>btrfs-extent-same is a wrapper around the FIDEDUPRANGE ioctl. extent-len and all offsets should be specified in bytes.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/5-filesystems/">filesystems</a>(5)</dd> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/8-btrfs/">btrfs</a>(8)</dd> 
<dt>•</dt> 
<dd>ioctl_fideduprange(2)</dd> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/8-xfs_io/">xfs_io</a>(8)</dd>
</dl>
