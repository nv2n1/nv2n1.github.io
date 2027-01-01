---
title: "nvme_set_feat_event_layout(2)"
name: "nvme_set_feat_event_layout"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_feat_event_layout/"
description: "enum nvme_set_feat_event_layout – This field indicates the set feature event layout"
---

<p>enum nvme_set_feat_event_layout – This field indicates the set feature event layout</p> <h2>SYNOPSIS</h2>
<p>enum nvme_set_feat_event_layout { NVME_SET_FEAT_EVENT_DW_COUNT_SHIFT , NVME_SET_FEAT_EVENT_CC_DW0_SHIFT , NVME_SET_FEAT_EVENT_MB_COUNT_SHIFT , NVME_SET_FEAT_EVENT_DW_COUNT_MASK , NVME_SET_FEAT_EVENT_CC_DW0_MASK , NVME_SET_FEAT_EVENT_MB_COUNT_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_SET_FEAT_EVENT_DW_COUNT_SHIFT</dt> 
<dd>Shift amount to get the Dword count from the <i>struct nvme_set_feature_event</i>.layout field.</dd> 
<dt>NVME_SET_FEAT_EVENT_CC_DW0_SHIFT</dt> 
<dd>Shift amount to get the logged command completion Dword 0 from the <i>struct nvme_set_feature_event</i>.layout field.</dd> 
<dt>NVME_SET_FEAT_EVENT_MB_COUNT_SHIFT</dt> 
<dd>Shift amount to get the memory buffer count from the <i>struct nvme_set_feature_event</i>.layout field.</dd> 
<dt>NVME_SET_FEAT_EVENT_DW_COUNT_MASK</dt> 
<dd>Mask to get the Dword count from the <i>struct</i> <i>nvme_set_feature_event</i>.layout field.</dd> 
<dt>NVME_SET_FEAT_EVENT_CC_DW0_MASK</dt> 
<dd>Mask to get the logged command completion Dword 0 from the <i>struct nvme_set_feature_event</i>.layout field.</dd> 
<dt>NVME_SET_FEAT_EVENT_MB_COUNT_MASK</dt> 
<dd>Mask to get the memory buffer count from the <i>struct</i> <i>nvme_set_feature_event</i>.layout field.</dd>
</dl>
