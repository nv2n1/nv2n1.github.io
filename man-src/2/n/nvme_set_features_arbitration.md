---
title: "nvme_set_features_arbitration(2)"
name: "nvme_set_features_arbitration"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_arbitration/"
description: "nvme_set_features_arbitration – Set arbitration features"
---

<p>nvme_set_features_arbitration – Set arbitration features</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_arbitration (int fd , __u8 ab , __u8 lpw , __u8 mpw , __u8 hpw , bool save , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>ab</dt> 
<dd>Arbitration Burst</dd> 
<dt>lpw</dt> 
<dd>Low Priority Weight</dd> 
<dt>mpw</dt> 
<dd>Medium Priority Weight</dd> 
<dt>hpw</dt> 
<dd>High Priority Weight</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
