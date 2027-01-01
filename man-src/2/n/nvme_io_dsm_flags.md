---
title: "nvme_io_dsm_flags(2)"
name: "nvme_io_dsm_flags"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_io_dsm_flags/"
description: "enum nvme_io_dsm_flags – Dataset Management flags"
---

<p>enum nvme_io_dsm_flags – Dataset Management flags</p> <h2>SYNOPSIS</h2>
<p>enum nvme_io_dsm_flags { NVME_IO_DSM_FREQ_UNSPEC , NVME_IO_DSM_FREQ_TYPICAL , NVME_IO_DSM_FREQ_RARE , NVME_IO_DSM_FREQ_READS , NVME_IO_DSM_FREQ_WRITES , NVME_IO_DSM_FREQ_RW , NVME_IO_DSM_FREQ_ONCE , NVME_IO_DSM_FREQ_PREFETCH , NVME_IO_DSM_FREQ_TEMP , NVME_IO_DSM_LATENCY_NONE , NVME_IO_DSM_LATENCY_IDLE , NVME_IO_DSM_LATENCY_NORM , NVME_IO_DSM_LATENCY_LOW , NVME_IO_DSM_SEQ_REQ , NVME_IO_DSM_COMPRESSED</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_IO_DSM_FREQ_UNSPEC</dt> 
<dd>No frequency information provided</dd> 
<dt>NVME_IO_DSM_FREQ_TYPICAL</dt> 
<dd>Typical number of reads and writes expected for this LBA range</dd> 
<dt>NVME_IO_DSM_FREQ_RARE</dt> 
<dd>Infrequent writes and infrequent reads to the LBA range indicated</dd> 
<dt>NVME_IO_DSM_FREQ_READS</dt> 
<dd>Infrequent writes and frequent reads to the LBA range indicated</dd> 
<dt>NVME_IO_DSM_FREQ_WRITES</dt> 
<dd>Frequent writes and infrequent reads to the LBA range indicated</dd> 
<dt>NVME_IO_DSM_FREQ_RW</dt> 
<dd>Frequent writes and frequent reads to the LBA range indicated</dd> 
<dt>NVME_IO_DSM_FREQ_ONCE</dt> 
 
<dt>NVME_IO_DSM_FREQ_PREFETCH</dt> 
 
<dt>NVME_IO_DSM_FREQ_TEMP</dt> 
 
<dt>NVME_IO_DSM_LATENCY_NONE</dt> 
<dd>No latency information provided</dd> 
<dt>NVME_IO_DSM_LATENCY_IDLE</dt> 
<dd>Longer latency acceptable</dd> 
<dt>NVME_IO_DSM_LATENCY_NORM</dt> 
<dd>Typical latency</dd> 
<dt>NVME_IO_DSM_LATENCY_LOW</dt> 
<dd>Smallest possible latency</dd> 
<dt>NVME_IO_DSM_SEQ_REQ</dt> 
 
<dt>NVME_IO_DSM_COMPRESSED</dt> 

</dl>
