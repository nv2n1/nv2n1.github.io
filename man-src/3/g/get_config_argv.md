---

title: "get_config_argv(3)"
name: "get_config_argv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_config_argv/"
description: "get_config_argv – Reads a token list from the configuration file. Allegro game programming library."
---

<p>get_config_argv – Reads a token list from the configuration file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char **get_config_argv(const char *section, const char *name, int *argc);</code></pre><h2>DESCRIPTION</h2>
<p>Reads a token list (words separated by spaces) from the current config file. The token list is stored in a temporary buffer that will be clobbered by the next call to get_config_argv(), so the data should not be expected to persist.</p> <h2>RETURN VALUE</h2>
<p>Returns an argv style argument list and sets `argc' to the number of retrieved tokens. If the variable is not present, returns NULL and sets argc to zero.</p>
 <h2>SEE ALSO</h2>
<p><b>set_config_file</b>(3alleg4), <b>get_config_string</b>(3alleg4), <b>get_config_float</b>(3alleg4), <b>get_config_hex</b>(3alleg4), <b>get_config_int</b>(3alleg4), <b>get_config_id</b>(3alleg4), <b>exconfig</b>(3alleg4)</p>
