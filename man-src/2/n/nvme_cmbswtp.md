---
title: "nvme_cmbswtp(2)"
name: "nvme_cmbswtp"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmbswtp/"
description: "enum nvme_cmbswtp – This field indicates the controller memory buffer sustained write throughput"
---

<p>enum nvme_cmbswtp – This field indicates the controller memory buffer sustained write throughput</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cmbswtp { NVME_CMBSWTP_CMBSWTU_SHIFT , NVME_CMBSWTP_CMBSWTV_SHIFT , NVME_CMBSWTP_CMBSWTU_MASK , NVME_CMBSWTP_CMBSWTV_MASK , NVME_CMBSWTP_CMBSWTU_B , NVME_CMBSWTP_CMBSWTU_1K , NVME_CMBSWTP_CMBSWTU_1M , NVME_CMBSWTP_CMBSWTU_1G</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CMBSWTP_CMBSWTU_SHIFT</dt> 
<dd>Shift amount to get the CMB sustained write throughput units</dd> 
<dt>NVME_CMBSWTP_CMBSWTV_SHIFT</dt> 
<dd>Shift amount to get the CMB sustained write throughput</dd> 
<dt>NVME_CMBSWTP_CMBSWTU_MASK</dt> 
<dd>Mask to get the CMB sustained write throughput units</dd> 
<dt>NVME_CMBSWTP_CMBSWTV_MASK</dt> 
<dd>Mask to get the CMB sustained write throughput</dd> 
<dt>NVME_CMBSWTP_CMBSWTU_B</dt> 
<dd>Bytes/second granularity</dd> 
<dt>NVME_CMBSWTP_CMBSWTU_1K</dt> 
<dd>1 KiB/second granularity</dd> 
<dt>NVME_CMBSWTP_CMBSWTU_1M</dt> 
<dd>1 MiB/second granularity</dd> 
<dt>NVME_CMBSWTP_CMBSWTU_1G</dt> 
<dd>1 GiB/second granularity</dd>
</dl>
