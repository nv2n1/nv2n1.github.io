---
title: "nvme_resv_cptpl(2)"
name: "nvme_resv_cptpl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_resv_cptpl/"
description: "enum nvme_resv_cptpl – Reservation Register – Change Persist Through Power Loss State"
---

<p>enum nvme_resv_cptpl – Reservation Register - Change Persist Through Power Loss State</p> <h2>SYNOPSIS</h2>
<p>enum nvme_resv_cptpl { NVME_RESERVATION_CPTPL_NO_CHANGE , NVME_RESERVATION_CPTPL_CLEAR , NVME_RESERVATION_CPTPL_PERSIST</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_RESERVATION_CPTPL_NO_CHANGE</dt> 
<dd>No change to PTPL state</dd> 
<dt>NVME_RESERVATION_CPTPL_CLEAR</dt> 
<dd>Reservations are released and registrants are cleared on a power on</dd> 
<dt>NVME_RESERVATION_CPTPL_PERSIST</dt> 
<dd>Reservations and registrants persist across a power loss</dd>
</dl>
