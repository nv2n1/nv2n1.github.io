---
title: "nvme_mi_mi_opcode(2)"
name: "nvme_mi_mi_opcode"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_mi_opcode/"
description: "enum nvme_mi_mi_opcode – Operation code for supported NVMe-MI commands."
---

<p>enum nvme_mi_mi_opcode – Operation code for supported NVMe-MI commands.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_mi_mi_opcode { nvme_mi_mi_opcode_mi_data_read , nvme_mi_mi_opcode_subsys_health_status_poll , nvme_mi_mi_opcode_configuration_set , nvme_mi_mi_opcode_configuration_get</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>nvme_mi_mi_opcode_mi_data_read</dt> 
<dd>Read NVMe-MI Data Structure</dd> 
<dt>nvme_mi_mi_opcode_subsys_health_status_poll</dt> 
<dd>Subsystem Health Status Poll</dd> 
<dt>nvme_mi_mi_opcode_configuration_set</dt> 
<dd>MI Configuration Set</dd> 
<dt>nvme_mi_mi_opcode_configuration_get</dt> 
<dd>MI Configuration Get</dd>
</dl>
