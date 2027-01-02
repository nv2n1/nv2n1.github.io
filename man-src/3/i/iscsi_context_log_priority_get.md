---
title: "iscsi_context_log_priority_get(3)"
name: "iscsi_context_log_priority_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_context_log_priority_get/"
description: "iscsi_context_log_priority_get – Get log priority."
---

<p>iscsi_context_log_priority_get – Get log priority.</p> <h2>SYNOPSIS</h2>
<pre><code>int iscsi_context_log_priority_get (struct iscsi_context *ctx);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctx</dt> 
<dd>Pointer of 'struct iscsi_context'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve current log priority. Valid log priority values are:</p>
<p>* LIBISCSI_LOG_PRIORITY_ERROR -- 3</p>
<p>* LIBISCSI_LOG_PRIORITY_WARNING -- 4</p>
<p>* LIBISCSI_LOG_PRIORITY_INFO -- 5</p>
<p>* LIBISCSI_LOG_PRIORITY_DEBUG -- 7</p> <h2>RETURN</h2>
<p>int, log priority.</p>
