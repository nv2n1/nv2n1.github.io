---
title: "nng_log_set_logger(3)"
name: "nng_log_set_logger"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_log_set_logger/"
description: "nng_log_set_logger – set logging handler"
---

<p>nng_log_set_logger – set logging handler</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef void (*nng_logger)(nng_log_level level, nng_log_facility facility,
    const char *msgid, const char *msg);
void nng_null_logger(nng_log_level, nng_log_facility, const char *, const char *);
void nng_stderr_logger(nng_log_level, nng_log_facility, const char *, const char *);
void nng_system_logger(nng_log_level, nng_log_facility, const char *, const char *);
void nng_log_set_logger(nng_logger logger);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_log_set_logger is used to set the base logging function to <i>logger</i>. The <i>logger</i> may be a user defined function to process log messages. Only a single logger may be registered at a time. If needed, the logger should make copies of either <i>msgid</i> or <i>msg</i>, as those may not be valid once the logger function returns.</p>
<p>The nng_null_logger function is an implementation of nng_logger that simply discards the content. This is the default logger, so logging is disabled by default.</p>
<p>The nng_stderr_logger function is an implementation that logs messages to the standard error stream. It will attempt to colorize messages by the severity, if the standard error is a terminal device. This can be supressed by setting either the NO_COLOR or NNG_LOG_NO_COLOR environment variables.</p>
<p>The nng_system_logger attempts to use an appropriate system facility to log messages. For POSIX systems, this means using syslog to process the messages. For other the nng_stderr_log may be used as a fallback.</p> <h2>SEE ALSO</h2>
<p>nng_log_set_facility(3), nng_log_set_level(3), nng_log(3)</p>
