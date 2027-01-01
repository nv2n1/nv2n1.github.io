---
title: "nvme_boot_partition_info(2)"
name: "nvme_boot_partition_info"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_boot_partition_info/"
description: "enum nvme_boot_partition_info – This field indicates the boot partition information"
---

<p>enum nvme_boot_partition_info – This field indicates the boot partition information</p> <h2>SYNOPSIS</h2>
<p>enum nvme_boot_partition_info { NVME_BOOT_PARTITION_INFO_BPSZ_SHIFT , NVME_BOOT_PARTITION_INFO_ABPID_SHIFT , NVME_BOOT_PARTITION_INFO_BPSZ_MASK , NVME_BOOT_PARTITION_INFO_ABPID_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_BOOT_PARTITION_INFO_BPSZ_SHIFT</dt> 
<dd>Shift amount to get the boot partition size from the <i>struct nvme_boot_partition</i>.bpinfo field.</dd> 
<dt>NVME_BOOT_PARTITION_INFO_ABPID_SHIFT</dt> 
<dd>Shift amount to get the active boot partition ID from the <i>struct nvme_boot_partition</i>.bpinfo field.</dd> 
<dt>NVME_BOOT_PARTITION_INFO_BPSZ_MASK</dt> 
<dd>Mask to get the boot partition size from the <i>struct nvme_boot_partition</i>.bpinfo field.</dd> 
<dt>NVME_BOOT_PARTITION_INFO_ABPID_MASK</dt> 
<dd>Mask to get the active boot partition ID from the <i>struct nvme_boot_partition</i>.bpinfo field.</dd>
</dl>
