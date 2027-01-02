---
title: "iscsi_context_log_func_set(3)"
name: "iscsi_context_log_func_set"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_context_log_func_set/"
description: "iscsi_context_log_func_set – Set log handler function."
---

<p>iscsi_context_log_func_set – Set log handler function.</p> <h2>SYNOPSIS</h2>
<pre><code>void iscsi_context_log_func_set (struct iscsi_context *ctx, void (*log_func) (struct iscsi_context *ctx, int priority, const char *file, int line, const char *func_name, const char *format, va_list args));</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctx</dt> 
<dd>Pointer of 'struct iscsi_context'. If this pointer is NULL, your program will be terminated by assert.</dd> 
<dt>log_func</dt> 
<dd>Pointer of log handler function.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set custom log handler. The log handler will be invoked when log message is equal or more important(less value) than log priority setting. Please check manpage libopeniscsiusr.h(3) for detail usage.</p> <h2>RETURN</h2>
<p>void</p>
