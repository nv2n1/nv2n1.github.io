---
title: "nvme_set_features_irq_coalesce(2)"
name: "nvme_set_features_irq_coalesce"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_irq_coalesce/"
description: "nvme_set_features_irq_coalesce – Set IRQ coalesce feature"
---

<p>nvme_set_features_irq_coalesce – Set IRQ coalesce feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_irq_coalesce (int fd , __u8 thr , __u8 time , bool save , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>thr</dt> 
<dd>Aggregation Threshold</dd> 
<dt>time</dt> 
<dd>Aggregation Time</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
