---
title: "ec_log_name(3)"
name: "ec_log_name"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_log_name/"
description: "ec_log_name – Return the log name associated with the log type identifier."
---

<p>ec_log_name – Return the log name associated with the log type identifier.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/log.h&gt;
const char * ec_log_name(
    int  type   /* The log type identifier. */
);</code></pre><h2>RETURN VALUE</h2>
<p>The name associated with the log type, or &quot;unknown&quot;. It always returns a valid string (never NULL).</p> <h2>SEE ALSO</h2>
<p><i>ec_log_fct_register</i>(3), <i>ec_log_level_set</i>(3), <i>ec_vlog</i>(3), <i>ec_log_level_get</i>(3), <i>ec_log</i>(3), <i>ec_log_default_cb</i>(3), <i>ec_log_type_register</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
