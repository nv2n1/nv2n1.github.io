---
title: "nvme_id_ns_dlfeat(2)"
name: "nvme_id_ns_dlfeat"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ns_dlfeat/"
description: "enum nvme_id_ns_dlfeat – This field indicates information about features that affect deallocating logical blocks for this namespace."
---

<p>enum nvme_id_ns_dlfeat – This field indicates information about features that affect deallocating logical blocks for this namespace.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ns_dlfeat { NVME_NS_DLFEAT_RB , NVME_NS_DLFEAT_RB_NR , NVME_NS_DLFEAT_RB_ALL_0S , NVME_NS_DLFEAT_RB_ALL_FS , NVME_NS_DLFEAT_WRITE_ZEROES , NVME_NS_DLFEAT_CRC_GUARD</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NS_DLFEAT_RB</dt> 
<dd>Mask to get the value of the read behavior</dd> 
<dt>NVME_NS_DLFEAT_RB_NR</dt> 
<dd>Read behvaior is not reported</dd> 
<dt>NVME_NS_DLFEAT_RB_ALL_0S</dt> 
<dd>A deallocated logical block returns all bytes cleared to 0h.</dd> 
<dt>NVME_NS_DLFEAT_RB_ALL_FS</dt> 
<dd>A deallocated logical block returns all bytes set to FFh.</dd> 
<dt>NVME_NS_DLFEAT_WRITE_ZEROES</dt> 
<dd>If set, indicates that the controller supports the Deallocate bit in the Write Zeroes command for this namespace.</dd> 
<dt>NVME_NS_DLFEAT_CRC_GUARD</dt> 
<dd>If set, indicates that the Guard field for deallocated logical blocks that contain protection information is set to the CRC for the value read from the deallocated logical block and its metadata</dd>
</dl>
