---
title: "libopeniscsiusr.h(3)"
name: "libopeniscsiusr-h"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libopeniscsiusr-h/"
description: "libopeniscsiusr.h – iSCSI userspace API."
---

<p>libopeniscsiusr.h – iSCSI userspace API.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libopeniscsiusr/libopeniscsiusr.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>All the libopeniscsiusr public functions ship their own man pages. You may use 'man -k iscsi' to find out and use 'man 3 &lt;function_name&gt;' to check the detail usage.</p>
 <h2>USAGE</h2>
<p>To use libopeniscsiusr in your project, we suggest to use the 'pkg-config' way:</p>
<p> <br/> * Add this line into your configure.ac:</p>
<p> <br/> PKG_CHECK_MODULES([LIBISCSIUSR], [libopeniscsiusr])</p>
<p> <br/> * Add these lines into your Makefile.am:</p>
<p> <br/> foo_LDFLAGS += $(LIBISCSIUSR_LIBS) <br/> foo_CFLAGS += $(LIBISCSIUSR_CFLAGS)</p>
 <h2>LOG HANDLING</h2>
<p>The log handler function could be set via 'iscsi_context_log_func_set()'. The log priority could be set via 'iscsi_context_log_priority_set()'.</p>
<p>By default, the log priorities is 'LIBISCSI_LOG_PRIORITY_WARNING'. By default, the log handler is print log to STDERR, and its code is listed below in case you want to take it as an example to create your own log handler.</p>
<p> <br/> #define _ISCSI_LOG_STRERR_ALIGN_WIDTH 80</p>
<p> <br/> void _iscsi_log_stderr(struct iscsi_context *ctx, int priority, <br/> const char *file, int line, <br/> const char *func_name, <br/> const char *format, va_list args) <br/> { <br/> int printed_bytes = 0;</p>
<p> <br/> printed_bytes += fprintf(stderr, &quot;iSCSI %s: &quot;, <br/> iscsi_log_priority_str(priority)); <br/> printed_bytes += vfprintf(stderr, format, args);</p>
<p> <br/> if (printed_bytes &lt; _ISCSI_LOG_STRERR_ALIGN_WIDTH) { <br/> fprintf(stderr, &quot;%*s # %s:%s():%d0, <br/> _ISCSI_LOG_STRERR_ALIGN_WIDTH - printed_bytes, <br/> &quot;&quot;, file, func_name, line); <br/> } else { <br/> fprintf(stderr, &quot; # %s:%s():%d0, file, func_name, <br/> line); <br/> } <br/> }</p>

 <h2>SAMPLE CODE</h2><p> struct iscsi_context *ctx = NULL; <br/> struct iscsi_session **ses = NULL; <br/> uint32_t se_count = 0; <br/> uint32_t i = 0; <br/> int rc = EXIT_SUCCESS;</p>
<p> <br/> ctx = iscsi_context_new(); <br/> iscsi_context_log_priority_set(ctx, LIBISCSI_LOG_PRIORITY_DEBUG);</p>
<p> <br/> if (iscsi_sessions_get(ctx, &amp;ses, &amp;se_count) != LIBISCSI_OK) { <br/> printf(&quot;FAILED0); <br/> rc = EXIT_FAILURE; <br/> } else { <br/> printf(&quot;0ot %&quot; PRIu32 &quot; iSCSI sessions0, se_count); <br/> for (i = 0; i &lt; se_count; ++i) <br/> printf(&quot;SID is %&quot; PRIu32 &quot;0, <br/> iscsi_session_sid_get(ses[i])); <br/> iscsi_sessions_free(ses, se_count); <br/> } <br/> iscsi_context_free(ctx); <br/> exit(rc);</p>
 <h2>LICENSE</h2>
<p>LGPLv3+</p>
 <h2>BUG</h2>
<p>Please report bug to https://github.com/open-iscsi/open-iscsi/issues</p>
