---
title: "nvme_dst_stc(2)"
name: "nvme_dst_stc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_dst_stc/"
description: "enum nvme_dst_stc – Action taken by the Device Self-test command"
---

<p>enum nvme_dst_stc – Action taken by the Device Self-test command</p> <h2>SYNOPSIS</h2>
<p>enum nvme_dst_stc { NVME_DST_STC_SHORT , NVME_DST_STC_LONG , NVME_DST_STC_HOST_INIT , NVME_DST_STC_VS , NVME_DST_STC_ABORT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_DST_STC_SHORT</dt> 
<dd>Start a short device self-test operation</dd> 
<dt>NVME_DST_STC_LONG</dt> 
<dd>Start an extended device self-test operation</dd> 
<dt>NVME_DST_STC_HOST_INIT</dt> 
<dd>Start a Host-Initiated Refresh operation</dd> 
<dt>NVME_DST_STC_VS</dt> 
<dd>Start a vendor specific device self-test operation</dd> 
<dt>NVME_DST_STC_ABORT</dt> 
<dd>Abort device self-test operation</dd>
</dl>
