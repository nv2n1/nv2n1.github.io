---
title: "set_config_data(3)"
name: "set_config_data"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_config_data/"
description: "set_config_data – Sets a block of configuration data. Allegro game programming library."
---

<p>set_config_data – Sets a block of configuration data. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_config_data(const char *data, int length);</code></pre><h2>DESCRIPTION</h2>
<p>Specifies a block of data to be used by all subsequent config functions, which you have already loaded from disk (eg. as part of some more complicated format of your own, or in a grabber datafile). This routine makes a copy of the information, so you can safely free the data after calling it.</p>
 <h2>SEE ALSO</h2>
<p><b>set_config_file</b>(3alleg4), <b>override_config_data</b>(3alleg4), <b>push_config_state</b>(3alleg4), <b>set_config_string</b>(3alleg4), <b>get_config_string</b>(3alleg4)</p>
