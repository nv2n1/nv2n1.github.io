---
title: "nvme_lockdown_log(2)"
name: "nvme_lockdown_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lockdown_log/"
description: "struct nvme_lockdown_log – Command and Feature Lockdown Log"
---

<p>struct nvme_lockdown_log – Command and Feature Lockdown Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lockdown_log {
__u8 cfila;
__u8 rsvd1[2];
__u8 lngth;
__u8 cfil[508];
};</code></pre><h2>Members</h2>
<dl> 
<dt>cfila</dt> 
<dd>Contents of the Command and Feature Identifier List field in the log page.</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>lngth</dt> 
<dd>Length of Command and Feature Identifier List field</dd> 
<dt>cfil</dt> 
<dd>Command and Feature Identifier List</dd>
</dl>
