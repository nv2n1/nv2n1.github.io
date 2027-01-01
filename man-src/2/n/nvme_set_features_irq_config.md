---
title: "nvme_set_features_irq_config(2)"
name: "nvme_set_features_irq_config"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_irq_config/"
description: "nvme_set_features_irq_config – Set IRQ config feature"
---

<p>nvme_set_features_irq_config – Set IRQ config feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_irq_config (int fd , __u16 iv , bool cd , bool save , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>iv</dt> 
<dd>Interrupt Vector</dd> 
<dt>cd</dt> 
<dd>Coalescing Disable</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
