---
title: "iscsi_context_log_priority_set(3)"
name: "iscsi_context_log_priority_set"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_context_log_priority_set/"
description: "iscsi_context_log_priority_set – Set log priority."
---

<p>iscsi_context_log_priority_set – Set log priority.</p> <h2>SYNOPSIS</h2>
<pre><code>void iscsi_context_log_priority_set (struct iscsi_context *ctx, int priority);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctx</dt> 
<dd>Pointer of 'struct iscsi_context'. If this pointer is NULL, your program will be terminated by assert.</dd> 
<dt>priority</dt> 
<dd>int, log priority.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>When library generates log message, only equal or more important(less value) message will be forwarded to log handler function. Valid log priority values are:</p>
<p>* LIBISCSI_LOG_PRIORITY_ERROR -- 3</p>
<p>* LIBISCSI_LOG_PRIORITY_WARNING -- 4</p>
<p>* LIBISCSI_LOG_PRIORITY_INFO -- 6</p>
<p>* LIBISCSI_LOG_PRIORITY_DEBUG -- 7</p> <h2>RETURN</h2>
<p>void</p>
