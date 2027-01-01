---
title: "nvme_ctrl_metadata_type(2)"
name: "nvme_ctrl_metadata_type"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_metadata_type/"
description: "enum nvme_ctrl_metadata_type – Controller Metadata Element Types"
---

<p>enum nvme_ctrl_metadata_type – Controller Metadata Element Types</p> <h2>SYNOPSIS</h2>
<p>enum nvme_ctrl_metadata_type { NVME_CTRL_METADATA_OS_CTRL_NAME , NVME_CTRL_METADATA_OS_DRIVER_NAME , NVME_CTRL_METADATA_OS_DRIVER_VER , NVME_CTRL_METADATA_PRE_BOOT_CTRL_NAME , NVME_CTRL_METADATA_PRE_BOOT_DRIVER_NAME , NVME_CTRL_METADATA_PRE_BOOT_DRIVER_VER , NVME_CTRL_METADATA_SYS_PROC_MODEL , NVME_CTRL_METADATA_CHIPSET_DRV_NAME , NVME_CTRL_METADATA_CHIPSET_DRV_VERSION , NVME_CTRL_METADATA_OS_NAME_AND_BUILD , NVME_CTRL_METADATA_SYS_PROD_NAME , NVME_CTRL_METADATA_FIRMWARE_VERSION , NVME_CTRL_METADATA_OS_DRIVER_FILENAME , NVME_CTRL_METADATA_DISPLAY_DRV_NAME , NVME_CTRL_METADATA_DISPLAY_DRV_VERSION , NVME_CTRL_METADATA_HOST_DET_FAIL_REC</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_METADATA_OS_CTRL_NAME</dt> 
<dd>Name of the controller in the operating system.</dd> 
<dt>NVME_CTRL_METADATA_OS_DRIVER_NAME</dt> 
<dd>Name of the driver in the operating system.</dd> 
<dt>NVME_CTRL_METADATA_OS_DRIVER_VER</dt> 
<dd>Version of the driver in the operating system.</dd> 
<dt>NVME_CTRL_METADATA_PRE_BOOT_CTRL_NAME</dt> 
<dd>Name of the controller in the pre-boot environment.</dd> 
<dt>NVME_CTRL_METADATA_PRE_BOOT_DRIVER_NAME</dt> 
<dd>Name of the driver in the pre-boot environment.</dd> 
<dt>NVME_CTRL_METADATA_PRE_BOOT_DRIVER_VER</dt> 
<dd>Version of the driver in the pre-boot environment.</dd> 
<dt>NVME_CTRL_METADATA_SYS_PROC_MODEL</dt> 
<dd>Model of the processor.</dd> 
<dt>NVME_CTRL_METADATA_CHIPSET_DRV_NAME</dt> 
<dd>Chipset driver name.</dd> 
<dt>NVME_CTRL_METADATA_CHIPSET_DRV_VERSION</dt> 
<dd>Chipset driver version.</dd> 
<dt>NVME_CTRL_METADATA_OS_NAME_AND_BUILD</dt> 
<dd>Operating system name and build.</dd> 
<dt>NVME_CTRL_METADATA_SYS_PROD_NAME</dt> 
<dd>System product name.</dd> 
<dt>NVME_CTRL_METADATA_FIRMWARE_VERSION</dt> 
<dd>Host firmware (e.g UEFI) version.</dd> 
<dt>NVME_CTRL_METADATA_OS_DRIVER_FILENAME</dt> 
<dd>Operating system driver filename.</dd> 
<dt>NVME_CTRL_METADATA_DISPLAY_DRV_NAME</dt> 
<dd>Display driver name.</dd> 
<dt>NVME_CTRL_METADATA_DISPLAY_DRV_VERSION</dt> 
<dd>Display driver version.</dd> 
<dt>NVME_CTRL_METADATA_HOST_DET_FAIL_REC</dt> 
<dd>Failure record.</dd>
</dl>
