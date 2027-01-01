---
title: "nvme_mi_dtyp(2)"
name: "nvme_mi_dtyp"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_dtyp/"
description: "enum nvme_mi_dtyp – Data Structure Type field."
---

<p>enum nvme_mi_dtyp – Data Structure Type field.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_mi_dtyp { nvme_mi_dtyp_subsys_info , nvme_mi_dtyp_port_info , nvme_mi_dtyp_ctrl_list , nvme_mi_dtyp_ctrl_info , nvme_mi_dtyp_opt_cmd_support , nvme_mi_dtyp_meb_support</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>nvme_mi_dtyp_subsys_info</dt> 
<dd>NVM Subsystem Information</dd> 
<dt>nvme_mi_dtyp_port_info</dt> 
<dd>Port information</dd> 
<dt>nvme_mi_dtyp_ctrl_list</dt> 
<dd>Controller List</dd> 
<dt>nvme_mi_dtyp_ctrl_info</dt> 
<dd>Controller Information</dd> 
<dt>nvme_mi_dtyp_opt_cmd_support</dt> 
<dd>Optionally Supported Command List</dd> 
<dt>nvme_mi_dtyp_meb_support</dt> 
<dd>Management Endpoint Buffer Command Support List</dd>
</dl> <h2>Description</h2>
<p>Data Structure Type field for Read NVMe-MI Data Structure command, used to indicate the particular structure to query from the endpoint.</p>
