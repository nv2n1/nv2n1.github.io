---
title: "nvme_get_logging_level(2)"
name: "nvme_get_logging_level"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_logging_level/"
description: "nvme_get_logging_level – Get current logging level"
---

<p>nvme_get_logging_level – Get current logging level</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_logging_level (nvme_root_t r , bool *log_pid , bool *log_tstamp );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd>nvme_root_t context</dd> 
<dt>log_pid</dt> 
<dd>Pointer to store a current value of logging of the PID flag at (optional).</dd> 
<dt>log_tstamp</dt> 
<dd>Pointer to store a current value of logging of the timestamp flag at (optional).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves current values of logging variables.</p> <h2>RETURN</h2>
<p>current log level value or DEFAULT_LOGLEVEL if not initialized.</p>
