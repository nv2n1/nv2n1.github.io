---
title: "nvme_set_features_lba_range(2)"
name: "nvme_set_features_lba_range"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_lba_range/"
description: "nvme_set_features_lba_range – Set LBA range feature"
---

<p>nvme_set_features_lba_range – Set LBA range feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_lba_range (int fd , __u32 nsid , __u8 nr_ranges , bool save , struct nvme_lba_range_type *data , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>nr_ranges</dt> 
<dd>Number of ranges in <i>data</i></dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>data</dt> 
<dd>User address of feature data</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
