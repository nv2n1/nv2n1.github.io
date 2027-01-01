---
title: "nvme_id_ctrl_oaes(2)"
name: "nvme_id_ctrl_oaes"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_oaes/"
description: "enum nvme_id_ctrl_oaes – Optional Asynchronous Events Supported"
---

<p>enum nvme_id_ctrl_oaes – Optional Asynchronous Events Supported</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_oaes { NVME_CTRL_OAES_NA_SHIFT , NVME_CTRL_OAES_FA_SHIFT , NVME_CTRL_OAES_ANA_SHIFT , NVME_CTRL_OAES_PLEA_SHIFT , NVME_CTRL_OAES_LBAS_SHIFT , NVME_CTRL_OAES_EGE_SHIFT , NVME_CTRL_OAES_NS_SHIFT , NVME_CTRL_OAES_TTH_SHIFT , NVME_CTRL_OAES_RGCNS_SHIFT , NVME_CTRL_OAES_ANSAN_SHIFT , NVME_CTRL_OAES_ZD_SHIFT , NVME_CTRL_OAES_DL_SHIFT , NVME_CTRL_OAES_NA_MASK , NVME_CTRL_OAES_FA_MASK , NVME_CTRL_OAES_ANA_MASK , NVME_CTRL_OAES_PLEA_MASK , NVME_CTRL_OAES_LBAS_MASK , NVME_CTRL_OAES_EGE_MASK , NVME_CTRL_OAES_NS_MASK , NVME_CTRL_OAES_TTH_MASK , NVME_CTRL_OAES_RGCNS_MASK , NVME_CTRL_OAES_ANSAN_MASK , NVME_CTRL_OAES_ZD_MASK , NVME_CTRL_OAES_DL_MASK , NVME_CTRL_OAES_NA , NVME_CTRL_OAES_FA , NVME_CTRL_OAES_ANA , NVME_CTRL_OAES_PLEA , NVME_CTRL_OAES_LBAS , NVME_CTRL_OAES_EGE , NVME_CTRL_OAES_NS , NVME_CTRL_OAES_TTH , NVME_CTRL_OAES_RGCNS , NVME_CTRL_OAES_ANSAN , NVME_CTRL_OAES_ZD , NVME_CTRL_OAES_DL</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_OAES_NA_SHIFT</dt> 
<dd>Shift amount to get the Namespace Attribute Notices event supported</dd> 
<dt>NVME_CTRL_OAES_FA_SHIFT</dt> 
<dd>Shift amount to get the Firmware Activation Notices event supported</dd> 
<dt>NVME_CTRL_OAES_ANA_SHIFT</dt> 
<dd>Shift amount to get the ANA Change Notices supported</dd> 
<dt>NVME_CTRL_OAES_PLEA_SHIFT</dt> 
<dd>Shift amount to get the Predictable Latency Event Aggregate Log Change Notices event supported</dd> 
<dt>NVME_CTRL_OAES_LBAS_SHIFT</dt> 
<dd>Shift amount to get the LBA Status Information Notices event supported</dd> 
<dt>NVME_CTRL_OAES_EGE_SHIFT</dt> 
<dd>Shift amount to get the Endurance Group Events Aggregate Log Change Notices event supported</dd> 
<dt>NVME_CTRL_OAES_NS_SHIFT</dt> 
<dd>Shift amount to get the Normal NVM Subsystem Shutdown event supported</dd> 
<dt>NVME_CTRL_OAES_TTH_SHIFT</dt> 
<dd>Shift amount to get the Temperature Threshold Hysteresis Recovery event supported</dd> 
<dt>NVME_CTRL_OAES_RGCNS_SHIFT</dt> 
<dd>Shift amount to get the Reachability Groups Change Notices supported</dd> 
<dt>NVME_CTRL_OAES_ANSAN_SHIFT</dt> 
<dd>Shift amount to get the Allocated Namespace Attribute Notices supported</dd> 
<dt>NVME_CTRL_OAES_ZD_SHIFT</dt> 
<dd>Shift amount to get the Zone Descriptor Change Notifications supported</dd> 
<dt>NVME_CTRL_OAES_DL_SHIFT</dt> 
<dd>Shift amount to get the Discover Log Page Change Notifications supported</dd> 
<dt>NVME_CTRL_OAES_NA_MASK</dt> 
<dd>Mask to get the Namespace Attribute Notices event supported</dd> 
<dt>NVME_CTRL_OAES_FA_MASK</dt> 
<dd>Mask to get the Firmware Activation Notices event supported</dd> 
<dt>NVME_CTRL_OAES_ANA_MASK</dt> 
<dd>Mask to get the ANA Change Notices supported</dd> 
<dt>NVME_CTRL_OAES_PLEA_MASK</dt> 
<dd>Mask to get the Predictable Latency Event Aggregate Log Change Notices event supported</dd> 
<dt>NVME_CTRL_OAES_LBAS_MASK</dt> 
<dd>Mask to get the LBA Status Information Notices event supported</dd> 
<dt>NVME_CTRL_OAES_EGE_MASK</dt> 
<dd>Mask to get the Endurance Group Events Aggregate Log Change Notices event supported</dd> 
<dt>NVME_CTRL_OAES_NS_MASK</dt> 
<dd>Mask to get the Normal NVM Subsystem Shutdown event supported</dd> 
<dt>NVME_CTRL_OAES_TTH_MASK</dt> 
<dd>Mask to get the Temperature Threshold Hysteresis Recovery event supported</dd> 
<dt>NVME_CTRL_OAES_RGCNS_MASK</dt> 
<dd>Mask to get the Reachability Groups Change Notices supported</dd> 
<dt>NVME_CTRL_OAES_ANSAN_MASK</dt> 
<dd>Mask to get the Allocated Namespace Attribute Notices supported</dd> 
<dt>NVME_CTRL_OAES_ZD_MASK</dt> 
<dd>Mask to get the Zone Descriptor Change Notifications supported</dd> 
<dt>NVME_CTRL_OAES_DL_MASK</dt> 
<dd>Mask to get the Discover Log Page Change Notifications supported</dd> 
<dt>NVME_CTRL_OAES_NA</dt> 
<dd>Namespace Attribute Notices event supported</dd> 
<dt>NVME_CTRL_OAES_FA</dt> 
<dd>Firmware Activation Notices event supported</dd> 
<dt>NVME_CTRL_OAES_ANA</dt> 
<dd>ANA Change Notices supported</dd> 
<dt>NVME_CTRL_OAES_PLEA</dt> 
<dd>Predictable Latency Event Aggregate Log Change Notices event supported</dd> 
<dt>NVME_CTRL_OAES_LBAS</dt> 
<dd>LBA Status Information Notices event supported</dd> 
<dt>NVME_CTRL_OAES_EGE</dt> 
<dd>Endurance Group Events Aggregate Log Change Notices event supported</dd> 
<dt>NVME_CTRL_OAES_NS</dt> 
<dd>Normal NVM Subsystem Shutdown event supported</dd> 
<dt>NVME_CTRL_OAES_TTH</dt> 
<dd>Temperature Threshold Hysteresis Recovery event supported</dd> 
<dt>NVME_CTRL_OAES_RGCNS</dt> 
<dd>Reachability Groups Change Notices supported</dd> 
<dt>NVME_CTRL_OAES_ANSAN</dt> 
<dd>Allocated Namespace Attribute Notices supported</dd> 
<dt>NVME_CTRL_OAES_ZD</dt> 
<dd>Zone Descriptor Change Notifications supported</dd> 
<dt>NVME_CTRL_OAES_DL</dt> 
<dd>Discover Log Page Change Notifications supported</dd>
</dl>
