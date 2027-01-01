---
title: "nvme_id_nsfeat(2)"
name: "nvme_id_nsfeat"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_nsfeat/"
description: "enum nvme_id_nsfeat – This field defines features of the namespace."
---

<p>enum nvme_id_nsfeat – This field defines features of the namespace.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_nsfeat { NVME_NS_FEAT_THIN , NVME_NS_FEAT_NATOMIC , NVME_NS_FEAT_DULBE , NVME_NS_FEAT_ID_REUSE , NVME_NS_FEAT_IO_OPT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NS_FEAT_THIN</dt> 
<dd>If set, indicates that the namespace supports thin provisioning. Specifically, the Namespace Capacity reported may be less than the Namespace Size.</dd> 
<dt>NVME_NS_FEAT_NATOMIC</dt> 
<dd>If set, indicates that the fields NAWUN, NAWUPF, and NACWU are defined for this namespace and should be used by the host for this namespace instead of the AWUN, AWUPF, and ACWU fields in the Identify Controller data structure.</dd> 
<dt>NVME_NS_FEAT_DULBE</dt> 
<dd>If set, indicates that the controller supports the Deallocated or Unwritten Logical Block error for this namespace.</dd> 
<dt>NVME_NS_FEAT_ID_REUSE</dt> 
<dd>If set, indicates that the value in the NGUID field for this namespace, if non- zero, is never reused by the controller and that the value in the EUI64 field for this namespace, if non-zero, is never reused by the controller.</dd> 
<dt>NVME_NS_FEAT_IO_OPT</dt> 
<dd>If set, indicates that the fields NPWG, NPWA, NPDG, NPDA, and NOWS are defined for this namespace and should be used by the host for I/O optimization</dd>
</dl>
