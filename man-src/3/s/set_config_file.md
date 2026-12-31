---
title: "set_config_file(3)"
name: "set_config_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_config_file/"
description: "set_config_file – Sets the configuration file. Allegro game programming library."
---

<p>set_config_file – Sets the configuration file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_config_file(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the configuration file to be used by all subsequent config functions. (Allegro will not search for this file in other locations as it does with allegro.cfg at the time of initialization.)</p>
<p>All pointers returned by previous calls to get_config_string() and other related functions are invalidated when you call this function! You can call this function before install_allegro() to change the configuration file, but after set_uformat() if you want to use a text encoding format other than the default.</p>
 <h2>SEE ALSO</h2>
<p><b>set_config_data</b>(3alleg4), <b>override_config_file</b>(3alleg4), <b>push_config_state</b>(3alleg4), <b>set_uformat</b>(3alleg4), <b>set_config_string</b>(3alleg4), <b>get_config_string</b>(3alleg4), <b>exconfig</b>(3alleg4)</p>
