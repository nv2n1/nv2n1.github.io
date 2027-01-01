---
title: "nng_log_get_level(3)"
name: "nng_log_get_level"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_log_get_level/"
description: "nng_log_get_level – get minimum level for logging messagse"
---

<p>nng_log_get_level – get minimum level for logging messagse</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef enum nng_log_level {
        NNG_LOG_NONE   = 0, // used for filters only, NNG suppresses these
        NNG_LOG_ERR    = 3,
        NNG_LOG_WARN   = 4,
        NNG_LOG_NOTICE = 5,
        NNG_LOG_INFO   = 6,
        NNG_LOG_DEBUG  = 7
} nng_log_level;
nng_log_level nng_log_set_level(void);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_log_get_level function is used to get the minimum severity to <i>level</i> for processing log messages. The intended use case is to avoid expensive operations used solely to provide debugging information in logs, if the logged content would merely be discarded.</p> <h2>SEE ALSO</h2>
<p>nng_log_set_facility(3), nng_log_set_level(3)</p>
