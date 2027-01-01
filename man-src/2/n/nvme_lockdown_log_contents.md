---
title: "nvme_lockdown_log_contents(2)"
name: "nvme_lockdown_log_contents"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lockdown_log_contents/"
description: "enum nvme_lockdown_log_contents – lockdown log page content attributes"
---

<p>enum nvme_lockdown_log_contents – lockdown log page content attributes</p> <h2>SYNOPSIS</h2>
<p>enum nvme_lockdown_log_contents { NVME_LOCKDOWN_SUPPORTED_CMD , NVME_LOCKDOWN_PROHIBITED_CMD , NVME_LOCKDOWN_PROHIBITED_OUTOFBAND_CMD</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LOCKDOWN_SUPPORTED_CMD</dt> 
<dd>Content value for Supported commands</dd> 
<dt>NVME_LOCKDOWN_PROHIBITED_CMD</dt> 
<dd>Content value for prohibited commands</dd> 
<dt>NVME_LOCKDOWN_PROHIBITED_OUTOFBAND_CMD</dt> 
<dd>Content value for prohibited side band commands</dd>
</dl>
