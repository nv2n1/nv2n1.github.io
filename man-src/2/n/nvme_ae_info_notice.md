---
title: "nvme_ae_info_notice(2)"
name: "nvme_ae_info_notice"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ae_info_notice/"
description: "enum nvme_ae_info_notice – Asynchronous Event Information – Notice"
---

<p>enum nvme_ae_info_notice – Asynchronous Event Information - Notice</p> <h2>SYNOPSIS</h2>
<p>enum nvme_ae_info_notice { NVME_AER_NOTICE_NS_CHANGED , NVME_AER_NOTICE_FW_ACT_STARTING , NVME_AER_NOTICE_TELEMETRY , NVME_AER_NOTICE_ANA , NVME_AER_NOTICE_PL_EVENT , NVME_AER_NOTICE_LBA_STATUS_ALERT , NVME_AER_NOTICE_EG_EVENT , NVME_AER_NOTICE_DISC_CHANGED</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_AER_NOTICE_NS_CHANGED</dt> 
<dd>Namespace Attribute Changed</dd> 
<dt>NVME_AER_NOTICE_FW_ACT_STARTING</dt> 
<dd>Firmware Activation Starting</dd> 
<dt>NVME_AER_NOTICE_TELEMETRY</dt> 
<dd>Telemetry Log Changed</dd> 
<dt>NVME_AER_NOTICE_ANA</dt> 
<dd>Asymmetric Namespace Access Change</dd> 
<dt>NVME_AER_NOTICE_PL_EVENT</dt> 
<dd>Predictable Latency Event Aggregate Log Change</dd> 
<dt>NVME_AER_NOTICE_LBA_STATUS_ALERT</dt> 
<dd>LBA Status Information Alert</dd> 
<dt>NVME_AER_NOTICE_EG_EVENT</dt> 
<dd>Endurance Group Event Aggregate Log Page Change</dd> 
<dt>NVME_AER_NOTICE_DISC_CHANGED</dt> 
<dd>Discovery Log Page Change</dd>
</dl>
