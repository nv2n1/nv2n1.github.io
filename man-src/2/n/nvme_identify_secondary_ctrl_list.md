---
title: "nvme_identify_secondary_ctrl_list(2)"
name: "nvme_identify_secondary_ctrl_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_secondary_ctrl_list/"
description: "nvme_identify_secondary_ctrl_list – Retrieves secondary controller list"
---

<p>nvme_identify_secondary_ctrl_list – Retrieves secondary controller list</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_secondary_ctrl_list (int fd , __u16 cntid , struct nvme_secondary_ctrl_list *sc_list );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>cntid</dt> 
<dd>Return controllers starting at this identifier</dd> 
<dt>sc_list</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>A Secondary Controller List is returned to the host for up to 127 secondary controllers associated with the primary controller processing this command. The list contains entries for controller identifiers greater than or equal to the value specified in the Controller Identifier (cntid).</p>
<p>See <i>struct nvme_secondary_ctrls_list</i> for a definition of the returned structure.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
