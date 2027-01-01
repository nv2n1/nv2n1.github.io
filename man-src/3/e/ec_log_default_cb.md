---
title: "ec_log_default_cb(3)"
name: "ec_log_default_cb"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_log_default_cb/"
description: "ec_log_default_cb – Default log handler."
---

<p>ec_log_default_cb – Default log handler.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/log.h&gt;
int ec_log_default_cb(
    int                type,    /* The log type identifier. */
    enum ec_log_level  level,   /* The log level. */
    void              *opaque,  /* Unused. */
    const char        *str      /* The string to be logged. */
);</code></pre><h2>DESCRIPTION</h2>
<p>This is the default log function that is used by the library. By default, it prints all logs whose level is WARNING or more critical. This level can be changed with <i>ec_log_level_set()</i>.</p> <h2>STRUCTURES</h2>
<pre><b></b>
<b>enum ec_log_level {</b>
<b></b>
<b></b>
<b>    </b><b>  </b><b></b><i>EC_LOG_EMERG</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>EC_LOG_ALERT</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>EC_LOG_CRIT</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>EC_LOG_ERR</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>EC_LOG_WARNING</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>EC_LOG_NOTICE</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>EC_LOG_INFO</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>EC_LOG_DEBUG</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_log_fct_register</i>(3), <i>ec_log_level_set</i>(3), <i>ec_vlog</i>(3), <i>ec_log_level_get</i>(3), <i>ec_log_name</i>(3), <i>ec_log</i>(3), <i>ec_log_type_register</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
