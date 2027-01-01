---
title: "nvme_mi_aem_handler_next_action(2)"
name: "nvme_mi_aem_handler_next_action"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_handler_next_action/"
description: "enum nvme_mi_aem_handler_next_action – Next action for the AEM state machine handler"
---

<p>enum nvme_mi_aem_handler_next_action – Next action for the AEM state machine handler</p> <h2>SYNOPSIS</h2>
<p>enum nvme_mi_aem_handler_next_action { NVME_MI_AEM_HNA_ACK , NVME_MI_AEM_HNA_NONE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_MI_AEM_HNA_ACK</dt> 
<dd>Send an ack for the AEM</dd> 
<dt>NVME_MI_AEM_HNA_NONE</dt> 
<dd>No further action</dd>
</dl> <h2>Description</h2>
<p>Used as return value for the AE callback generated when calling nvme_mi_aem_process</p>
