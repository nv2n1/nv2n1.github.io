---
title: "ec_log_level_get(3)"
name: "ec_log_level_get"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_log_level_get/"
description: "ec_log_level_get – Get the global log level."
---

<p>ec_log_level_get – Get the global log level.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/log.h&gt;
enum ec_log_level ec_log_level_get(
    void  
);</code></pre><h2>DESCRIPTION</h2>
<p>This level is used by the default log handler, <i>ec_log_default_cb()</i>. All messages that are at least as critical as the default level are displayed.</p> <h2>RETURN VALUE</h2>
<p>The current global log level</p> <h2>SEE ALSO</h2>
<p><i>ec_log_fct_register</i>(3), <i>ec_log_level_set</i>(3), <i>ec_vlog</i>(3), <i>ec_log_name</i>(3), <i>ec_log</i>(3), <i>ec_log_default_cb</i>(3), <i>ec_log_type_register</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
