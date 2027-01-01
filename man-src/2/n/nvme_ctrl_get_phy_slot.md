---
title: "nvme_ctrl_get_phy_slot(2)"
name: "nvme_ctrl_get_phy_slot"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_phy_slot/"
description: "nvme_ctrl_get_phy_slot – PCI physical slot number of a controller"
---

<p>nvme_ctrl_get_phy_slot – PCI physical slot number of a controller</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_ctrl_get_phy_slot (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd>
</dl> <h2>RETURN</h2>
<p>PCI physical slot number of <i>c</i> or empty string if slot number is not present.</p>
