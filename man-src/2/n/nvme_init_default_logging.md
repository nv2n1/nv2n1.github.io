---
title: "nvme_init_default_logging(2)"
name: "nvme_init_default_logging"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_init_default_logging/"
description: "nvme_init_default_logging – Initialize default (fallback) logging"
---

<p>nvme_init_default_logging – Initialize default (fallback) logging</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_init_default_logging (FILE *fp , int lvl , bool log_pid , bool log_tstamp );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fp</dt> 
<dd>File descriptor for logging messages</dd> 
<dt>lvl</dt> 
<dd>Logging level to set</dd> 
<dt>log_pid</dt> 
<dd>Boolean to enable logging of the PID</dd> 
<dt>log_tstamp</dt> 
<dd>Boolean to enable logging of the timestamp</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the default logging settings for the library in case the root object is absent.</p>
