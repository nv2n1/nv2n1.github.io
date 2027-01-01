---
title: "nvme_psd_workload(2)"
name: "nvme_psd_workload"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_psd_workload/"
description: "enum nvme_psd_workload – Specifies a workload hint in the Power Management Feature (see &struct nvme_psd.apw) to inform the NVM subsystem or indicate the conditions for the active power level."
---

<p>enum nvme_psd_workload – Specifies a workload hint in the Power Management Feature (see &amp;struct nvme_psd.apw) to inform the NVM subsystem or indicate the conditions for the active power level.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_psd_workload { NVME_PSD_WORKLOAD_NP , NVME_PSD_WORKLOAD_1 , NVME_PSD_WORKLOAD_2</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PSD_WORKLOAD_NP</dt> 
<dd>The workload is unknown or not provided.</dd> 
<dt>NVME_PSD_WORKLOAD_1</dt> 
<dd>Extended Idle Period with a Burst of Random Write consists of five minutes of idle followed by thirty-two random write commands of size 1 MiB submitted to a single controller while all other controllers in the NVM subsystem are idle, and then thirty (30) seconds of idle.</dd> 
<dt>NVME_PSD_WORKLOAD_2</dt> 
<dd>Heavy Sequential Writes consists of 80,000 sequential write commands of size 128 KiB submitted to a single controller while all other controllers in the NVM subsystem are idle. The submission queue(s) should be sufficiently large allowing the host to ensure there are multiple commands pending at all times during the workload.</dd>
</dl>
