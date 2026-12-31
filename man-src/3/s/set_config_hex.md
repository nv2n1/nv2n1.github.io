---
title: "set_config_hex(3)"
name: "set_config_hex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_config_hex/"
description: "set_config_hex – Writes a hexadecimal integer in the configuration file. Allegro game programming library."
---

<p>set_config_hex – Writes a hexadecimal integer in the configuration file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_config_hex(const char *section, const char *name, int val);</code></pre><h2>DESCRIPTION</h2>
<p>Writes an integer variable to the current config file, in hexadecimal format. See the comments about set_config_string().</p>
 <h2>SEE ALSO</h2>
<p><b>set_config_file</b>(3alleg4), <b>get_config_hex</b>(3alleg4), <b>set_config_string</b>(3alleg4), <b>set_config_float</b>(3alleg4), <b>set_config_int</b>(3alleg4), <b>set_config_id</b>(3alleg4)</p>
