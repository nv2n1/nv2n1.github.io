---
title: "nvme_mi_aem_config(2)"
name: "nvme_mi_aem_config"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_config/"
description: "struct nvme_mi_aem_config – Provided for nvme_mi_aem_enable"
---

<p>struct nvme_mi_aem_config – Provided for nvme_mi_aem_enable</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_aem_config {
enum nvme_mi_aem_handler_next_action (*aem_handler)(nvme_mi_ep_t ep,size_t num_events, void *userdata);
struct nvme_mi_aem_enabled_map enabled_map;
bool envfa;
bool empfa;
bool encfa;
__u8 aemd;
__u8 aerd;
};</code></pre><h2>Members</h2>
<dl> 
<dt>aem_handler</dt> 
<dd>Callback function for application processing of events</dd> 
<dt>enabled_map</dt> 
<dd>Map indicating which AE should be enabled on the endpoint</dd> 
<dt>envfa</dt> 
<dd>Enable SR-IOV virtual functions AE</dd> 
<dt>empfa</dt> 
<dd>Enable SR-IOV physical functions AE</dd> 
<dt>encfa</dt> 
<dd>Enable PCIe functions AE</dd> 
<dt>aemd</dt> 
<dd>AEM Delay (time in seconds from when event happens to AEM being batched and sent)</dd> 
<dt>aerd</dt> 
<dd>AEM Retry Delay (time in 100s of ms between AEM retries from the endpoint)</dd>
</dl> <h2>Description</h2>
<p>Application callbacks for nvme_mi_aem_process will be able to call nvme_mi_aem_get_next_event which will return a pointer to such an identifier for the next event the application should parse</p>
