---
title: "nvme_init_logging(2)"
name: "nvme_init_logging"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_init_logging/"
description: "nvme_init_logging – Initialize logging"
---

<p>nvme_init_logging – Initialize logging</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_init_logging (nvme_root_t r , int lvl , bool log_pid , bool log_tstamp );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd>nvme_root_t context</dd> 
<dt>lvl</dt> 
<dd>Logging level to set</dd> 
<dt>log_pid</dt> 
<dd>Boolean to enable logging of the PID</dd> 
<dt>log_tstamp</dt> 
<dd>Boolean to enable logging of the timestamp</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the default logging variables for the library.</p>
