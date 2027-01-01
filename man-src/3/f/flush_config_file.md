---
title: "flush_config_file(3)"
name: "flush_config_file"
section: "3"
letter: "f"
url: "/docs/linux/man/3-flush_config_file/"
description: "flush_config_file – Flushes the current config file to disk. Allegro game programming library."
---

<p>flush_config_file – Flushes the current config file to disk. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void flush_config_file();</code></pre><h2>DESCRIPTION</h2>
<p>Writes the current config file to disk if the contents have changed since it was loaded or since the latest call to the function.</p>
 <h2>SEE ALSO</h2>
<p><b>set_config_file</b>(3alleg4), <b>override_config_file</b>(3alleg4), <b>push_config_state</b>(3alleg4)</p>
