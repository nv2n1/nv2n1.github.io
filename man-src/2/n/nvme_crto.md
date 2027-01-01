---
title: "nvme_crto(2)"
name: "nvme_crto"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_crto/"
description: "enum nvme_crto – This field indicates the controller ready timeouts"
---

<p>enum nvme_crto – This field indicates the controller ready timeouts</p> <h2>SYNOPSIS</h2>
<p>enum nvme_crto { NVME_CRTO_CRWMT_SHIFT , NVME_CRTO_CRIMT_SHIFT , NVME_CRTO_CRWMT_MASK , NVME_CRTO_CRIMT_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CRTO_CRWMT_SHIFT</dt> 
<dd>Shift amount to get the controller ready with media timeout</dd> 
<dt>NVME_CRTO_CRIMT_SHIFT</dt> 
<dd>Shift amount to get the controller ready independent of media timeout</dd> 
<dt>NVME_CRTO_CRWMT_MASK</dt> 
<dd>Mask to get the controller ready with media timeout</dd> 
<dt>NVME_CRTO_CRIMT_MASK</dt> 
<dd>Mask to get the controller ready independent of media timeout</dd>
</dl>
