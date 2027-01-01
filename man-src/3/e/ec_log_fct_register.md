---
title: "ec_log_fct_register(3)"
name: "ec_log_fct_register"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_log_fct_register/"
description: "ec_log_fct_register – Register a user log function."
---

<p>ec_log_fct_register – Register a user log function.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/log.h&gt;
int ec_log_fct_register(
    /*
     * Function pointer that will be invoked for each log call. If the
     * parameter is NULL, ec_log_default_cb() is used.
     */
    ec_log_t  usr_log,
    void     *opaque    /* Opaque pointer passed to the log function. */
);</code></pre><h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_log_level_set</i>(3), <i>ec_vlog</i>(3), <i>ec_log_level_get</i>(3), <i>ec_log_name</i>(3), <i>ec_log</i>(3), <i>ec_log_default_cb</i>(3), <i>ec_log_type_register</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
