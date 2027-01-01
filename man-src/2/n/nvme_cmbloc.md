---
title: "nvme_cmbloc(2)"
name: "nvme_cmbloc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmbloc/"
description: "enum nvme_cmbloc – This field indicates the controller memory buffer location"
---

<p>enum nvme_cmbloc – This field indicates the controller memory buffer location</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cmbloc { NVME_CMBLOC_BIR_SHIFT , NVME_CMBLOC_CQMMS_SHIFT , NVME_CMBLOC_CQPDS_SHIFT , NVME_CMBLOC_CDPLMS_SHIFT , NVME_CMBLOC_CDPCILS_SHIFT , NVME_CMBLOC_CDMMMS_SHIFT , NVME_CMBLOC_CQDA_SHIFT , NVME_CMBLOC_OFST_SHIFT , NVME_CMBLOC_BIR_MASK , NVME_CMBLOC_CQMMS_MASK , NVME_CMBLOC_CQPDS_MASK , NVME_CMBLOC_CDPLMS_MASK , NVME_CMBLOC_CDPCILS_MASK , NVME_CMBLOC_CDMMMS_MASK , NVME_CMBLOC_CQDA_MASK , NVME_CMBLOC_OFST_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CMBLOC_BIR_SHIFT</dt> 
<dd>Shift amount to get the base indicator register</dd> 
<dt>NVME_CMBLOC_CQMMS_SHIFT</dt> 
<dd>Shift amount to get the CMB queue mixed memory support</dd> 
<dt>NVME_CMBLOC_CQPDS_SHIFT</dt> 
<dd>Shift amount to get the CMB queue physically discontiguous support</dd> 
<dt>NVME_CMBLOC_CDPLMS_SHIFT</dt> 
<dd>Shift amount to get the CMB data pointer mixed locations support</dd> 
<dt>NVME_CMBLOC_CDPCILS_SHIFT</dt> 
<dd>Shift amount to get the CMB data pointer and command independent locations support</dd> 
<dt>NVME_CMBLOC_CDMMMS_SHIFT</dt> 
<dd>Shift amount to get the CMB data metadata mixed memory support</dd> 
<dt>NVME_CMBLOC_CQDA_SHIFT</dt> 
<dd>Shift amount to get the CMB queue dword alignment</dd> 
<dt>NVME_CMBLOC_OFST_SHIFT</dt> 
<dd>Shift amount to get the offset</dd> 
<dt>NVME_CMBLOC_BIR_MASK</dt> 
<dd>Mask to get the base indicator register</dd> 
<dt>NVME_CMBLOC_CQMMS_MASK</dt> 
<dd>Mask to get the CMB queue mixed memory support</dd> 
<dt>NVME_CMBLOC_CQPDS_MASK</dt> 
<dd>Mask to get the CMB queue physically discontiguous support</dd> 
<dt>NVME_CMBLOC_CDPLMS_MASK</dt> 
<dd>Mask to get the CMB data pointer mixed locations support</dd> 
<dt>NVME_CMBLOC_CDPCILS_MASK</dt> 
<dd>Mask to get the CMB data pointer and command independent locations support</dd> 
<dt>NVME_CMBLOC_CDMMMS_MASK</dt> 
<dd>Mask to get the CMB data metadata mixed memory support</dd> 
<dt>NVME_CMBLOC_CQDA_MASK</dt> 
<dd>Mask to get the CMB queue dword alignment</dd> 
<dt>NVME_CMBLOC_OFST_MASK</dt> 
<dd>Mask to get the offset</dd>
</dl>
