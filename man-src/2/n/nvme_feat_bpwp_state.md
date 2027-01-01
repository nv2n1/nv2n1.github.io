---
title: "nvme_feat_bpwp_state(2)"
name: "nvme_feat_bpwp_state"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_feat_bpwp_state/"
description: "enum nvme_feat_bpwp_state – Boot Partition Write Protection State"
---

<p>enum nvme_feat_bpwp_state – Boot Partition Write Protection State</p> <h2>SYNOPSIS</h2>
<p>enum nvme_feat_bpwp_state { NVME_FEAT_BPWPS_CHANGE_NOT_REQUESTED , NVME_FEAT_BPWPS_WRITE_UNLOCKED , NVME_FEAT_BPWPS_WRITE_LOCKED , NVME_FEAT_BPWPS_WRITE_LOCKED_PWR_CYCLE , NVME_FEAT_BPWPS_WRITE_PROTECTION_RPMB</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FEAT_BPWPS_CHANGE_NOT_REQUESTED</dt> 
<dd>Change in state not requested</dd> 
<dt>NVME_FEAT_BPWPS_WRITE_UNLOCKED</dt> 
<dd>Write Unlocked</dd> 
<dt>NVME_FEAT_BPWPS_WRITE_LOCKED</dt> 
<dd>Write Locked</dd> 
<dt>NVME_FEAT_BPWPS_WRITE_LOCKED_PWR_CYCLE</dt> 
<dd>Write Locked Until Power Cycle</dd> 
<dt>NVME_FEAT_BPWPS_WRITE_PROTECTION_RPMB</dt> 
<dd>Write Protection controlled by RPMB</dd>
</dl>
