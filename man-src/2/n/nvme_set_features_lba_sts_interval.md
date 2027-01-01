---
title: "nvme_set_features_lba_sts_interval(2)"
name: "nvme_set_features_lba_sts_interval"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_lba_sts_interval/"
description: "nvme_set_features_lba_sts_interval – Set LBA status information feature"
---

<p>nvme_set_features_lba_sts_interval – Set LBA status information feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_lba_sts_interval (int fd , __u16 lsiri , __u16 lsipi , bool save , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>lsiri</dt> 
<dd>LBA Status Information Report Interval</dd> 
<dt>lsipi</dt> 
<dd>LBA Status Information Poll Interval</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
