---
title: "nvme_id_ctrl_oacs(2)"
name: "nvme_id_ctrl_oacs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_oacs/"
description: "enum nvme_id_ctrl_oacs – Flags indicating the optional Admin commands and features supported by the controller, see &struct nvme_id_ctrl.oacs."
---

<p>enum nvme_id_ctrl_oacs – Flags indicating the optional Admin commands and features supported by the controller, see &amp;struct nvme_id_ctrl.oacs.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_oacs { NVME_CTRL_OACS_SSRS_SHIFT , NVME_CTRL_OACS_FNVMS_SHIFT , NVME_CTRL_OACS_FWDS_SHIFT , NVME_CTRL_OACS_NMS_SHIFT , NVME_CTRL_OACS_DSTS_SHIFT , NVME_CTRL_OACS_DIRS_SHIFT , NVME_CTRL_OACS_NSRS_SHIFT , NVME_CTRL_OACS_VMS_SHIFT , NVME_CTRL_OACS_DBCS_SHIFT , NVME_CTRL_OACS_GLSS_SHIFT , NVME_CTRL_OACS_CFLS_SHIFT , NVME_CTRL_OACS_HMLMS_SHIFT , NVME_CTRL_OACS_SSRS_MASK , NVME_CTRL_OACS_FNVMS_MASK , NVME_CTRL_OACS_FWDS_MASK , NVME_CTRL_OACS_NMS_MASK , NVME_CTRL_OACS_DSTS_MASK , NVME_CTRL_OACS_DIRS_MASK , NVME_CTRL_OACS_NSRS_MASK , NVME_CTRL_OACS_VMS_MASK , NVME_CTRL_OACS_DBCS_MASK , NVME_CTRL_OACS_GLSS_MASK , NVME_CTRL_OACS_CFLS_MASK , NVME_CTRL_OACS_HMLMS_MASK , NVME_CTRL_OACS_SECURITY , NVME_CTRL_OACS_FORMAT , NVME_CTRL_OACS_FW , NVME_CTRL_OACS_NS_MGMT , NVME_CTRL_OACS_SELF_TEST , NVME_CTRL_OACS_DIRECTIVES , NVME_CTRL_OACS_NVME_MI , NVME_CTRL_OACS_VIRT_MGMT , NVME_CTRL_OACS_DBBUF_CFG , NVME_CTRL_OACS_LBA_STATUS , NVME_CTRL_OACS_CMD_FEAT_LD , NVME_CTRL_OACS_HMLM</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_OACS_SSRS_SHIFT</dt> 
<dd>Shift amount to get the Security Send Receive supported</dd> 
<dt>NVME_CTRL_OACS_FNVMS_SHIFT</dt> 
<dd>Shift amount to get the Format NVM supported</dd> 
<dt>NVME_CTRL_OACS_FWDS_SHIFT</dt> 
<dd>Shift amount to get the Firmware Download supported</dd> 
<dt>NVME_CTRL_OACS_NMS_SHIFT</dt> 
<dd>Shift amount to get the Namespace Management supported</dd> 
<dt>NVME_CTRL_OACS_DSTS_SHIFT</dt> 
<dd>Shift amount to get the Device Self-test supported</dd> 
<dt>NVME_CTRL_OACS_DIRS_SHIFT</dt> 
<dd>Shift amount to get the Directives supported</dd> 
<dt>NVME_CTRL_OACS_NSRS_SHIFT</dt> 
<dd>Shift amount to get the NVMe-MI Send Receive supported</dd> 
<dt>NVME_CTRL_OACS_VMS_SHIFT</dt> 
<dd>Shift amount to get the Virtualization Management supported</dd> 
<dt>NVME_CTRL_OACS_DBCS_SHIFT</dt> 
<dd>Shift amount to get the Doorbell Buffer Config supported</dd> 
<dt>NVME_CTRL_OACS_GLSS_SHIFT</dt> 
<dd>Shift amount to get the Get LBA Status supported</dd> 
<dt>NVME_CTRL_OACS_CFLS_SHIFT</dt> 
<dd>Shift amount to get the Command and Feature Lockdown supported</dd> 
<dt>NVME_CTRL_OACS_HMLMS_SHIFT</dt> 
<dd>Shift amount to get the Host Managed Live Migration support</dd> 
<dt>NVME_CTRL_OACS_SSRS_MASK</dt> 
<dd>Mask to get the Security Send Receive supported</dd> 
<dt>NVME_CTRL_OACS_FNVMS_MASK</dt> 
<dd>Mask to get the Format NVM supported</dd> 
<dt>NVME_CTRL_OACS_FWDS_MASK</dt> 
<dd>Mask to get the Firmware Download supported</dd> 
<dt>NVME_CTRL_OACS_NMS_MASK</dt> 
<dd>Mask to get the Namespace Management supported</dd> 
<dt>NVME_CTRL_OACS_DSTS_MASK</dt> 
<dd>Mask to get the Device Self-test supported</dd> 
<dt>NVME_CTRL_OACS_DIRS_MASK</dt> 
<dd>Mask to get the Directives supported</dd> 
<dt>NVME_CTRL_OACS_NSRS_MASK</dt> 
<dd>Mask to get the NVMe-MI Send Receive supported</dd> 
<dt>NVME_CTRL_OACS_VMS_MASK</dt> 
<dd>Mask to get the Virtualization Management supported</dd> 
<dt>NVME_CTRL_OACS_DBCS_MASK</dt> 
<dd>Mask to get the Doorbell Buffer Config supported</dd> 
<dt>NVME_CTRL_OACS_GLSS_MASK</dt> 
<dd>Mask to get the Get LBA Status supported</dd> 
<dt>NVME_CTRL_OACS_CFLS_MASK</dt> 
<dd>Mask to get the Command and Feature Lockdown supported</dd> 
<dt>NVME_CTRL_OACS_HMLMS_MASK</dt> 
<dd>Mask to get the Host Managed Live Migration support</dd> 
<dt>NVME_CTRL_OACS_SECURITY</dt> 
<dd>If set, then the controller supports the Security Send and Security Receive commands.</dd> 
<dt>NVME_CTRL_OACS_FORMAT</dt> 
<dd>If set then the controller supports the Format NVM command.</dd> 
<dt>NVME_CTRL_OACS_FW</dt> 
<dd>If set, then the controller supports the Firmware Commit and Firmware Image Download commands.</dd> 
<dt>NVME_CTRL_OACS_NS_MGMT</dt> 
<dd>If set, then the controller supports the Namespace Management capability</dd> 
<dt>NVME_CTRL_OACS_SELF_TEST</dt> 
<dd>If set, then the controller supports the Device Self-test command.</dd> 
<dt>NVME_CTRL_OACS_DIRECTIVES</dt> 
<dd>If set, then the controller supports Directives and the Directive Send and Directive Receive commands.</dd> 
<dt>NVME_CTRL_OACS_NVME_MI</dt> 
<dd>If set, then the controller supports the NVMe-MI Send and NVMe-MI Receive commands.</dd> 
<dt>NVME_CTRL_OACS_VIRT_MGMT</dt> 
<dd>If set, then the controller supports the Virtualization Management command.</dd> 
<dt>NVME_CTRL_OACS_DBBUF_CFG</dt> 
<dd>If set, then the controller supports the Doorbell Buffer Config command.</dd> 
<dt>NVME_CTRL_OACS_LBA_STATUS</dt> 
<dd>If set, then the controller supports the Get LBA Status capability.</dd> 
<dt>NVME_CTRL_OACS_CMD_FEAT_LD</dt> 
<dd>If set, then the controller supports the command and feature lockdown capability.</dd> 
<dt>NVME_CTRL_OACS_HMLM</dt> 
<dd>If set, then the controller supports the command and Host Managed Live Migration capability.</dd>
</dl>
