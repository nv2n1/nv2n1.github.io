---
title: "ec_log_type_register(3)"
name: "ec_log_type_register"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_log_type_register/"
description: "ec_log_type_register – Register a named log type."
---

<p>ec_log_type_register – Register a named log type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/log.h&gt;
int ec_log_type_register(
    struct ec_log_type   *type   /* The log type to register. */
);</code></pre><h2>DESCRIPTION</h2>
<p>Register a new log type, which is identified by its name. The function returns a log identifier associated with the log name. If the name is already registered, the function just returns its identifier.</p> <h2>STRUCTURES</h2>
<pre>A structure describing a log type.
It is defined as a static structure by the <i>EC_LOG_TYPE_REGISTER()</i> macro.
<b></b>
<b>struct ec_log_type {</b>
<b></b>
<b></b>
<b>    </b><b>enum   </b><b></b><i>level</i><b>;</b>
<b></b><b></b>
<b>    </b><b>int    </b><b></b><i>id</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>The log type identifier on success (positive or zero), -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_log_fct_register</i>(3), <i>ec_log_level_set</i>(3), <i>ec_vlog</i>(3), <i>ec_log_level_get</i>(3), <i>ec_log_name</i>(3), <i>ec_log</i>(3), <i>ec_log_default_cb</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
