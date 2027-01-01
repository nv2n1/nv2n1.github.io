---
title: "nvme_thermal_exc_event(2)"
name: "nvme_thermal_exc_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_thermal_exc_event/"
description: "struct nvme_thermal_exc_event – Thermal Excursion Event Data"
---

<p>struct nvme_thermal_exc_event – Thermal Excursion Event Data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_thermal_exc_event {
__u8 over_temp;
__u8 threshold;
};</code></pre><h2>Members</h2>
<dl> 
<dt>over_temp</dt> 
<dd>Over Temperature</dd> 
<dt>threshold</dt> 
<dd>temperature threshold</dd>
</dl>
