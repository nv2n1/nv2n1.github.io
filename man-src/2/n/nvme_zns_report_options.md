---
title: "nvme_zns_report_options(2)"
name: "nvme_zns_report_options"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_report_options/"
description: "enum nvme_zns_report_options – Zone Management Receive – Zone Receive Action Specific Field"
---

<p>enum nvme_zns_report_options – Zone Management Receive - Zone Receive Action Specific Field</p> <h2>SYNOPSIS</h2>
<p>enum nvme_zns_report_options { NVME_ZNS_ZRAS_REPORT_ALL , NVME_ZNS_ZRAS_REPORT_EMPTY , NVME_ZNS_ZRAS_REPORT_IMPL_OPENED , NVME_ZNS_ZRAS_REPORT_EXPL_OPENED , NVME_ZNS_ZRAS_REPORT_CLOSED , NVME_ZNS_ZRAS_REPORT_FULL , NVME_ZNS_ZRAS_REPORT_READ_ONLY , NVME_ZNS_ZRAS_REPORT_OFFLINE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_ZNS_ZRAS_REPORT_ALL</dt> 
<dd>List all zones</dd> 
<dt>NVME_ZNS_ZRAS_REPORT_EMPTY</dt> 
<dd>List the zones in the ZSE:Empty state</dd> 
<dt>NVME_ZNS_ZRAS_REPORT_IMPL_OPENED</dt> 
<dd>List the zones in the ZSIO:Implicitly Opened state</dd> 
<dt>NVME_ZNS_ZRAS_REPORT_EXPL_OPENED</dt> 
<dd>List the zones in the ZSEO:Explicitly Opened state</dd> 
<dt>NVME_ZNS_ZRAS_REPORT_CLOSED</dt> 
<dd>List the zones in the ZSC:Closed state</dd> 
<dt>NVME_ZNS_ZRAS_REPORT_FULL</dt> 
<dd>List the zones in the ZSF:Full state</dd> 
<dt>NVME_ZNS_ZRAS_REPORT_READ_ONLY</dt> 
<dd>List the zones in the ZSRO:Read Only state</dd> 
<dt>NVME_ZNS_ZRAS_REPORT_OFFLINE</dt> 
<dd>List the zones in the ZSO:Offline state</dd>
</dl>
