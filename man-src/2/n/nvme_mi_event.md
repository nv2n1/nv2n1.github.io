---
title: "nvme_mi_event(2)"
name: "nvme_mi_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_event/"
description: "struct nvme_mi_event – AE event information structure"
---

<p>struct nvme_mi_event – AE event information structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_event {
uint8_t aeoi;
uint8_t aessi;
uint32_t aeocidi;
void *spec_info;
size_t spec_info_len;
void *vend_spec_info;
size_t vend_spec_info_len;
};</code></pre><h2>Members</h2>
<dl> 
<dt>aeoi</dt> 
<dd>Event identifier</dd> 
<dt>aessi</dt> 
<dd>Event occurrence scope info</dd> 
<dt>aeocidi</dt> 
<dd>Event occurrence scope ID info</dd> 
<dt>spec_info</dt> 
<dd>Specific info buffer</dd> 
<dt>spec_info_len</dt> 
<dd>Length of specific info buffer</dd> 
<dt>vend_spec_info</dt> 
<dd>Vendor specific info buffer</dd> 
<dt>vend_spec_info_len</dt> 
<dd>Length of vendor specific info buffer</dd>
</dl> <h2>Description</h2>
<p>Application callbacks for nvme_mi_aem_process will be able to call nvme_mi_aem_get_next_event which will return a pointer to such an identifier for the next event the application should parse</p>
