---
title: "nvme_set_features_endurance_evt_cfg(2)"
name: "nvme_set_features_endurance_evt_cfg"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_endurance_evt_cfg/"
description: "nvme_set_features_endurance_evt_cfg – Set endurance event config feature"
---

<p>nvme_set_features_endurance_evt_cfg – Set endurance event config feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_endurance_evt_cfg (int fd , __u16 endgid , __u8 egwarn , bool save , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>endgid</dt> 
<dd>Endurance Group Identifier</dd> 
<dt>egwarn</dt> 
<dd>Flags to enable warning, see <i>enum nvme_eg_critical_warning_flags</i></dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
