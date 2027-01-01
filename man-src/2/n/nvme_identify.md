---
title: "nvme_identify(2)"
name: "nvme_identify"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify/"
description: "nvme_identify – Send the NVMe Identify command"
---

<p>nvme_identify – Send the NVMe Identify command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify (struct nvme_identify_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_identify_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Identify command returns a data buffer that describes information about the NVM subsystem, the controller or the namespace(s).</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
