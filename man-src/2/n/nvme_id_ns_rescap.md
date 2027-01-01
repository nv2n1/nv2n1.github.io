---
title: "nvme_id_ns_rescap(2)"
name: "nvme_id_ns_rescap"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ns_rescap/"
description: "enum nvme_id_ns_rescap – This field indicates the reservation capabilities of the namespace."
---

<p>enum nvme_id_ns_rescap – This field indicates the reservation capabilities of the namespace.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ns_rescap { NVME_NS_RESCAP_PTPL , NVME_NS_RESCAP_WE , NVME_NS_RESCAP_EA , NVME_NS_RESCAP_WERO , NVME_NS_RESCAP_EARO , NVME_NS_RESCAP_WEAR , NVME_NS_RESCAP_EAAR , NVME_NS_RESCAP_IEK_13</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NS_RESCAP_PTPL</dt> 
<dd>If set, indicates that the namespace supports the Persist Through Power Loss capability.</dd> 
<dt>NVME_NS_RESCAP_WE</dt> 
<dd>If set, indicates that the namespace supports the Write Exclusive reservation type.</dd> 
<dt>NVME_NS_RESCAP_EA</dt> 
<dd>If set, indicates that the namespace supports the Exclusive Access reservation type.</dd> 
<dt>NVME_NS_RESCAP_WERO</dt> 
<dd>If set, indicates that the namespace supports the Write Exclusive - Registrants Only reservation type.</dd> 
<dt>NVME_NS_RESCAP_EARO</dt> 
<dd>If set, indicates that the namespace supports the Exclusive Access - Registrants Only reservation type.</dd> 
<dt>NVME_NS_RESCAP_WEAR</dt> 
<dd>If set, indicates that the namespace supports the Write Exclusive - All Registrants reservation type.</dd> 
<dt>NVME_NS_RESCAP_EAAR</dt> 
<dd>If set, indicates that the namespace supports the Exclusive Access - All Registrants reservation type.</dd> 
<dt>NVME_NS_RESCAP_IEK_13</dt> 
<dd>If set, indicates that Ignore Existing Key is used as defined in revision 1.3 or later of this specification.</dd>
</dl>
