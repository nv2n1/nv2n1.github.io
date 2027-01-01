---
title: "nvme_ctrl_identify(2)"
name: "nvme_ctrl_identify"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_identify/"
description: "nvme_ctrl_identify – Issues an 'identify controller' command"
---

<p>nvme_ctrl_identify – Issues an 'identify controller' command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ctrl_identify (nvme_ctrl_t c , struct nvme_id_ctrl *id );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd> 
<dt>id</dt> 
<dd>Identify controller data structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Issues an 'identify controller' command to <i>c</i> and copies the data into <i>id</i>.</p> <h2>RETURN</h2>
<p>0 on success or -1 on failure.</p>
