---
title: "nvme_pel_ehai(2)"
name: "nvme_pel_ehai"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pel_ehai/"
description: "enum nvme_pel_ehai – This field indicates the persistent event header additional information"
---

<p>enum nvme_pel_ehai – This field indicates the persistent event header additional information</p> <h2>SYNOPSIS</h2>
<p>enum nvme_pel_ehai { NVME_PEL_EHAI_PIT_SHIFT , NVME_PEL_EHAI_RSVD_SHIFT , NVME_PEL_EHAI_PIT_MASK , NVME_PEL_EHAI_RSVD_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PEL_EHAI_PIT_SHIFT</dt> 
<dd>Shift amount to get the reporting context port identifier from the <i>struct nvme_persistent_event_log</i>.rci field.</dd> 
<dt>NVME_PEL_EHAI_RSVD_SHIFT</dt> 
<dd>Shift amount to get the reserved reporting context from the <i>struct nvme_persistent_event_log</i>.rci field.</dd> 
<dt>NVME_PEL_EHAI_PIT_MASK</dt> 
<dd>Mask to get the reporting context port identifier from the <i>struct nvme_st_result</i>.dsts field.</dd> 
<dt>NVME_PEL_EHAI_RSVD_MASK</dt> 
<dd>Mask to get the reserved reporting context from the <i>struct nvme_st_result</i>.dsts field.</dd>
</dl>
