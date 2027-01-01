---
title: "nvme_identify_endurance_group_list(2)"
name: "nvme_identify_endurance_group_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_endurance_group_list/"
description: "nvme_identify_endurance_group_list – Endurance group list data"
---

<p>nvme_identify_endurance_group_list – Endurance group list data</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_endurance_group_list (int fd , __u16 endgrp_id , struct nvme_id_endurance_group_list *list );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>endgrp_id</dt> 
<dd>Endurance group identifier</dd> 
<dt>list</dt> 
<dd>Array of endurance group identifiers</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
