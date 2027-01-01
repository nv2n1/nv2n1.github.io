---
title: "nvme_pel_rci(2)"
name: "nvme_pel_rci"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pel_rci/"
description: "enum nvme_pel_rci – This field indicates the persistent event log reporting context"
---

<p>enum nvme_pel_rci – This field indicates the persistent event log reporting context</p> <h2>SYNOPSIS</h2>
<p>enum nvme_pel_rci { NVME_PEL_RCI_RCPID_SHIFT , NVME_PEL_RCI_RCPIT_SHIFT , NVME_PEL_RCI_RCE_SHIFT , NVME_PEL_RCI_RSVD_SHIFT , NVME_PEL_RCI_RCPID_MASK , NVME_PEL_RCI_RCPIT_MASK , NVME_PEL_RCI_RCE_MASK , NVME_PEL_RCI_RSVD_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PEL_RCI_RCPID_SHIFT</dt> 
<dd>Shift amount to get the reporting context port identifier from the <i>struct nvme_persistent_event_log</i>.rci field.</dd> 
<dt>NVME_PEL_RCI_RCPIT_SHIFT</dt> 
<dd>Shift amount to get the reporting context port identifier type from the <i>struct nvme_persistent_event_log</i>.rci field.</dd> 
<dt>NVME_PEL_RCI_RCE_SHIFT</dt> 
<dd>Shift amount to get the reporting context exists from the <i>struct nvme_persistent_event_log</i>.rci field.</dd> 
<dt>NVME_PEL_RCI_RSVD_SHIFT</dt> 
<dd>Shift amount to get the reserved reporting context from the <i>struct nvme_persistent_event_log</i>.rci field.</dd> 
<dt>NVME_PEL_RCI_RCPID_MASK</dt> 
<dd>Mask to get the reporting context port identifier from the <i>struct nvme_persistent_event_log</i>.rci field.</dd> 
<dt>NVME_PEL_RCI_RCPIT_MASK</dt> 
<dd>Mask to get the reporting context port identifier type from the <i>struct nvme_persistent_event_log</i>.rci field.</dd> 
<dt>NVME_PEL_RCI_RCE_MASK</dt> 
<dd>Mask to get the reporting context exists from the <i>struct nvme_persistent_event_log</i>.rci field.</dd> 
<dt>NVME_PEL_RCI_RSVD_MASK</dt> 
<dd>Mask to get the reserved reporting context from the <i>struct nvme_persistent_event_log</i>.rci field.</dd>
</dl>
