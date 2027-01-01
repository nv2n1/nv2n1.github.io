---
title: "nvme_subsystem_get_fw_rev(2)"
name: "nvme_subsystem_get_fw_rev"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_subsystem_get_fw_rev/"
description: "nvme_subsystem_get_fw_rev – Return the firmware rev of subsystem"
---

<p>nvme_subsystem_get_fw_rev – Return the firmware rev of subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_subsystem_get_fw_rev (nvme_subsystem_t s );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd>nvme_subsystem_t object</dd>
</dl> <h2>RETURN</h2>
<p>Firmware revision of the current subsystem</p>
