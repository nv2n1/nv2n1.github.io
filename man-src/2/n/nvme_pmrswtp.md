---
title: "nvme_pmrswtp(2)"
name: "nvme_pmrswtp"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pmrswtp/"
description: "enum nvme_pmrswtp – This field indicates the persistent memory region sustained write throughput"
---

<p>enum nvme_pmrswtp – This field indicates the persistent memory region sustained write throughput</p> <h2>SYNOPSIS</h2>
<p>enum nvme_pmrswtp { NVME_PMRSWTP_PMRSWTU_SHIFT , NVME_PMRSWTP_PMRSWTV_SHIFT , NVME_PMRSWTP_PMRSWTU_MASK , NVME_PMRSWTP_PMRSWTV_MASK , NVME_PMRSWTP_PMRSWTU_BPS , NVME_PMRSWTP_PMRSWTU_KBPS , NVME_PMRSWTP_PMRSWTU_MBPS , NVME_PMRSWTP_PMRSWTU_GBPS</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PMRSWTP_PMRSWTU_SHIFT</dt> 
<dd>Shift amount to get the PMR sustained write throughput units</dd> 
<dt>NVME_PMRSWTP_PMRSWTV_SHIFT</dt> 
<dd>Shift amount to get the PMR sustained write throughput</dd> 
<dt>NVME_PMRSWTP_PMRSWTU_MASK</dt> 
<dd>Mask to get the PMR sustained write throughput units</dd> 
<dt>NVME_PMRSWTP_PMRSWTV_MASK</dt> 
<dd>Mask to get the PMR sustained write throughput</dd> 
<dt>NVME_PMRSWTP_PMRSWTU_BPS</dt> 
<dd>Bytes per second</dd> 
<dt>NVME_PMRSWTP_PMRSWTU_KBPS</dt> 
<dd>1 KiB / s</dd> 
<dt>NVME_PMRSWTP_PMRSWTU_MBPS</dt> 
<dd>1 MiB / s</dd> 
<dt>NVME_PMRSWTP_PMRSWTU_GBPS</dt> 
<dd>1 GiB / s</dd>
</dl>
