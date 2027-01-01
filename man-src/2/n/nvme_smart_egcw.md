---
title: "nvme_smart_egcw(2)"
name: "nvme_smart_egcw"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_smart_egcw/"
description: "enum nvme_smart_egcw – Endurance Group Critical Warning Summary"
---

<p>enum nvme_smart_egcw – Endurance Group Critical Warning Summary</p> <h2>SYNOPSIS</h2>
<p>enum nvme_smart_egcw { NVME_SMART_EGCW_SPARE , NVME_SMART_EGCW_DEGRADED , NVME_SMART_EGCW_RO</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_SMART_EGCW_SPARE</dt> 
<dd>If set, then the available spare capacity of one or more Endurance Groups has fallen below the threshold.</dd> 
<dt>NVME_SMART_EGCW_DEGRADED</dt> 
<dd>If set, then the reliability of one or more Endurance Groups has been degraded due to significant media related errors or any internal error that degrades NVM subsystem reliability.</dd> 
<dt>NVME_SMART_EGCW_RO</dt> 
<dd>If set, then the namespaces in one or more Endurance Groups have been placed in read only mode not as a result of a change in the write protection state of a namespace.</dd>
</dl>
