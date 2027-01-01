---
title: "nvme_cc(2)"
name: "nvme_cc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cc/"
description: "enum nvme_cc – This field indicates the controller configuration"
---

<p>enum nvme_cc – This field indicates the controller configuration</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cc { NVME_CC_EN_SHIFT , NVME_CC_CSS_SHIFT , NVME_CC_MPS_SHIFT , NVME_CC_AMS_SHIFT , NVME_CC_SHN_SHIFT , NVME_CC_IOSQES_SHIFT , NVME_CC_IOCQES_SHIFT , NVME_CC_CRIME_SHIFT , NVME_CC_EN_MASK , NVME_CC_CSS_MASK , NVME_CC_MPS_MASK , NVME_CC_AMS_MASK , NVME_CC_SHN_MASK , NVME_CC_CRIME_MASK , NVME_CC_IOSQES_MASK , NVME_CC_IOCQES_MASK , NVME_CC_CSS_NVM , NVME_CC_CSS_CSI , NVME_CC_CSS_ADMIN , NVME_CC_AMS_RR , NVME_CC_AMS_WRRU , NVME_CC_AMS_VS , NVME_CC_SHN_NONE , NVME_CC_SHN_NORMAL , NVME_CC_SHN_ABRUPT , NVME_CC_CRWME , NVME_CC_CRIME</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CC_EN_SHIFT</dt> 
<dd>Shift amount to get the enable</dd> 
<dt>NVME_CC_CSS_SHIFT</dt> 
<dd>Shift amount to get the I/O command set selected</dd> 
<dt>NVME_CC_MPS_SHIFT</dt> 
<dd>Shift amount to get the memory page size</dd> 
<dt>NVME_CC_AMS_SHIFT</dt> 
<dd>Shift amount to get the arbitration mechanism selected</dd> 
<dt>NVME_CC_SHN_SHIFT</dt> 
<dd>Shift amount to get the shutdown notification</dd> 
<dt>NVME_CC_IOSQES_SHIFT</dt> 
<dd>Shift amount to get the I/O submission queue entry size</dd> 
<dt>NVME_CC_IOCQES_SHIFT</dt> 
<dd>Shift amount to get the I/O completion queue entry size</dd> 
<dt>NVME_CC_CRIME_SHIFT</dt> 
<dd>Shift amount to get the controller ready independent of media enable</dd> 
<dt>NVME_CC_EN_MASK</dt> 
<dd>Mask to get the enable</dd> 
<dt>NVME_CC_CSS_MASK</dt> 
<dd>Mask to get the I/O command set selected</dd> 
<dt>NVME_CC_MPS_MASK</dt> 
<dd>Mask to get the memory page size</dd> 
<dt>NVME_CC_AMS_MASK</dt> 
<dd>Mask to get the arbitration mechanism selected</dd> 
<dt>NVME_CC_SHN_MASK</dt> 
<dd>Mask to get the shutdown notification</dd> 
<dt>NVME_CC_CRIME_MASK</dt> 
<dd>Mask to get the I/O submission queue entry size</dd> 
<dt>NVME_CC_IOSQES_MASK</dt> 
<dd>Mask to get the I/O completion queue entry size</dd> 
<dt>NVME_CC_IOCQES_MASK</dt> 
<dd>Mask to get the controller ready independent of media enable</dd> 
<dt>NVME_CC_CSS_NVM</dt> 
<dd>NVM command set</dd> 
<dt>NVME_CC_CSS_CSI</dt> 
<dd>All supported I/O command sets</dd> 
<dt>NVME_CC_CSS_ADMIN</dt> 
<dd>Admin command set only</dd> 
<dt>NVME_CC_AMS_RR</dt> 
<dd>Round robin</dd> 
<dt>NVME_CC_AMS_WRRU</dt> 
<dd>Weighted round robin with urgent priority class</dd> 
<dt>NVME_CC_AMS_VS</dt> 
<dd>Vendor specific</dd> 
<dt>NVME_CC_SHN_NONE</dt> 
<dd>No notification; no effect</dd> 
<dt>NVME_CC_SHN_NORMAL</dt> 
<dd>Normal shutdown notification</dd> 
<dt>NVME_CC_SHN_ABRUPT</dt> 
<dd>Abrupt shutdown notification</dd> 
<dt>NVME_CC_CRWME</dt> 
<dd>Controller ready with media enable</dd> 
<dt>NVME_CC_CRIME</dt> 
<dd>Controller ready independent of media enable</dd>
</dl>
