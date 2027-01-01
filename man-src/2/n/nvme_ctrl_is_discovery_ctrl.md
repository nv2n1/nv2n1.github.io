---
title: "nvme_ctrl_is_discovery_ctrl(2)"
name: "nvme_ctrl_is_discovery_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_is_discovery_ctrl/"
description: "nvme_ctrl_is_discovery_ctrl – Check the 'discovery_ctrl' flag"
---

<p>nvme_ctrl_is_discovery_ctrl – Check the 'discovery_ctrl' flag</p> <h2>SYNOPSIS</h2>
<pre><code>bool nvme_ctrl_is_discovery_ctrl (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller to be checked</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the value of the 'discovery_ctrl' flag which specifies whether <i>c</i> connects to a discovery subsystem.</p> <h2>RETURN</h2>
<p>Value of the 'discover_ctrl' flag</p>
