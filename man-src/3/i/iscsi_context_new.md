---
title: "iscsi_context_new(3)"
name: "iscsi_context_new"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_context_new/"
description: "iscsi_context_new – Create struct iscsi_context."
---

<p>iscsi_context_new – Create struct iscsi_context.</p> <h2>SYNOPSIS</h2>
<pre><code>struct iscsi_context * iscsi_context_new (void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>void</dt> 
<dd>no arguments</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The default logging level (LIBISCSI_LOG_PRIORITY_DEFAULT) is LIBISCSI_LOG_PRIORITY_WARNING which means only warning and error message will be forward to log handler function. The default log handler function will print log message to STDERR, to change so, please use <b>iscsi_context_log_func_set</b> to set your own log handler, check manpage libopeniscsiusr.h(3) for detail.</p> <h2>RETURN</h2>
<p>Pointer of 'struct iscsi_context'. Should be freed by <b>iscsi_context_free</b>.</p>
