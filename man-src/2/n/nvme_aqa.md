---
title: "nvme_aqa(2)"
name: "nvme_aqa"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_aqa/"
description: "enum nvme_aqa – This field indicates the admin queue attributes"
---

<p>enum nvme_aqa – This field indicates the admin queue attributes</p> <h2>SYNOPSIS</h2>
<p>enum nvme_aqa { NVME_AQA_ASQS_SHIFT , NVME_AQA_ACQS_SHIFT , NVME_AQA_ASQS_MASK , NVME_AQA_ACQS_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_AQA_ASQS_SHIFT</dt> 
<dd>Shift amount to get the admin submission queue size</dd> 
<dt>NVME_AQA_ACQS_SHIFT</dt> 
<dd>Shift amount to get the admin completion queue size</dd> 
<dt>NVME_AQA_ASQS_MASK</dt> 
<dd>Mask to get the admin submission queue size</dd> 
<dt>NVME_AQA_ACQS_MASK</dt> 
<dd>Mask to get the admin completion queue size</dd>
</dl>
