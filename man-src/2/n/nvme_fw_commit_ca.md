---
title: "nvme_fw_commit_ca(2)"
name: "nvme_fw_commit_ca"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fw_commit_ca/"
description: "enum nvme_fw_commit_ca – Firmware Commit – Commit Action"
---

<p>enum nvme_fw_commit_ca – Firmware Commit - Commit Action</p> <h2>SYNOPSIS</h2>
<p>enum nvme_fw_commit_ca { NVME_FW_COMMIT_CA_REPLACE , NVME_FW_COMMIT_CA_REPLACE_AND_ACTIVATE , NVME_FW_COMMIT_CA_SET_ACTIVE , NVME_FW_COMMIT_CA_REPLACE_AND_ACTIVATE_IMMEDIATE , NVME_FW_COMMIT_CA_REPLACE_BOOT_PARTITION , NVME_FW_COMMIT_CA_ACTIVATE_BOOT_PARTITION</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FW_COMMIT_CA_REPLACE</dt> 
<dd>Downloaded image replaces the existing image, if any, in the specified Firmware Slot. The newly placed image is not activated.</dd> 
<dt>NVME_FW_COMMIT_CA_REPLACE_AND_ACTIVATE</dt> 
<dd>Downloaded image replaces the existing image, if any, in the specified Firmware Slot. The newly placed image is activated at the next Controller Level Reset.</dd> 
<dt>NVME_FW_COMMIT_CA_SET_ACTIVE</dt> 
<dd>The existing image in the specified Firmware Slot is activated at the next Controller Level Reset.</dd> 
<dt>NVME_FW_COMMIT_CA_REPLACE_AND_ACTIVATE_IMMEDIATE</dt> 
<dd>Downloaded image replaces the existing image, if any, in the specified Firmware Slot and is then activated immediately. If there is not a newly downloaded image, then the existing image in the specified firmware slot is activated immediately.</dd> 
<dt>NVME_FW_COMMIT_CA_REPLACE_BOOT_PARTITION</dt> 
<dd>Downloaded image replaces the Boot Partition specified by the Boot Partition ID field.</dd> 
<dt>NVME_FW_COMMIT_CA_ACTIVATE_BOOT_PARTITION</dt> 
<dd>Mark the Boot Partition specified in the BPID field as active and update BPINFO.ABPID.</dd>
</dl>
