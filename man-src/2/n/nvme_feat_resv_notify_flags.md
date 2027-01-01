---
title: "nvme_feat_resv_notify_flags(2)"
name: "nvme_feat_resv_notify_flags"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_feat_resv_notify_flags/"
description: "enum nvme_feat_resv_notify_flags – Reservation Notification Configuration"
---

<p>enum nvme_feat_resv_notify_flags – Reservation Notification Configuration</p> <h2>SYNOPSIS</h2>
<p>enum nvme_feat_resv_notify_flags { NVME_FEAT_RESV_NOTIFY_REGPRE , NVME_FEAT_RESV_NOTIFY_RESREL , NVME_FEAT_RESV_NOTIFY_RESPRE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FEAT_RESV_NOTIFY_REGPRE</dt> 
<dd>Mask Registration Preempted Notification</dd> 
<dt>NVME_FEAT_RESV_NOTIFY_RESREL</dt> 
<dd>Mask Reservation Released Notification</dd> 
<dt>NVME_FEAT_RESV_NOTIFY_RESPRE</dt> 
<dd>Mask Reservation Preempted Notification</dd>
</dl>
