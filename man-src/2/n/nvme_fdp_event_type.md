---
title: "nvme_fdp_event_type(2)"
name: "nvme_fdp_event_type"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_event_type/"
description: "enum nvme_fdp_event_type – FDP Event Types"
---

<p>enum nvme_fdp_event_type – FDP Event Types</p> <h2>SYNOPSIS</h2>
<p>enum nvme_fdp_event_type { NVME_FDP_EVENT_RUNFW , NVME_FDP_EVENT_RUTLE , NVME_FDP_EVENT_RESET , NVME_FDP_EVENT_PID , NVME_FDP_EVENT_REALLOC , NVME_FDP_EVENT_MODIFY</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FDP_EVENT_RUNFW</dt> 
<dd>Reclaim Unit Not Fully Written</dd> 
<dt>NVME_FDP_EVENT_RUTLE</dt> 
<dd>Reclaim Unit Time Limit Exceeded</dd> 
<dt>NVME_FDP_EVENT_RESET</dt> 
<dd>Controller Level Reset Modified Reclaim Unit Handles</dd> 
<dt>NVME_FDP_EVENT_PID</dt> 
<dd>Invalid Placement Identifier</dd> 
<dt>NVME_FDP_EVENT_REALLOC</dt> 
<dd>Media Reallocated</dd> 
<dt>NVME_FDP_EVENT_MODIFY</dt> 
<dd>Implicitly Modified Reclaim Unit Handle</dd>
</dl>
