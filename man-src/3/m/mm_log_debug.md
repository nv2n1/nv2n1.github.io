---
title: "mm_log_debug(3)"
name: "mm_log_debug"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mm_log_debug/"
description: "mm_log_fatal, mm_log_error, mm_log_warn, mm_log_info, mm_log_debug – Add a formatted message to the log file"
---

<p>mm_log_fatal, mm_log_error, mm_log_warn, mm_log_info, mm_log_debug – Add a formatted message to the log file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mmlog.h&gt;
void mm_log_fatal(msg, ...);
void mm_log_error(msg, ...);
void mm_log_warn(msg, ...);
void mm_log_info(msg, ...);
void mm_log_debug(msg, ...);</code></pre><p>Link with -lmmlib</p><h2>DESCRIPTION</h2>
<p>Those macros writes a log entry (using <b>mm_log</b>(3)) using the level specified by the macro name. If the preprocessor definition <i>MM_LOG_MAXLEVEL</i> is smaller than the corresponding level of the macro, this macros is simply not exanded in the code.</p>
<p>The module name in the location string is defined by <i>MM_LOG_MODULE_NAME</i>. If unset when including <b>mmlog.h</b>, this definition is initialized to the value of <i>PACKAGE_NAME</i>. If <i>MM_LOG_VERBOSE_LOCATION</i> is defined, the filename and line number are prepended to the location string.</p> <h2>RETURN VALUE</h2>
<p>None.</p> <h2>THREAD SAFETY</h2>
<p><b>mm_log</b>() is thread-safe.</p>
