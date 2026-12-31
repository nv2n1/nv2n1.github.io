---

title: "list_config_sections(3)"
name: "list_config_sections"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list_config_sections/"
description: "list_config_sections – Lists the names of all sections available in the current configuration. Allegro game programming library."
---

<p>list_config_sections – Lists the names of all sections available in the current configuration. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int list_config_sections(const char ***names);</code></pre><h2>DESCRIPTION</h2>
<p>The names parameter is a pointer to an array of strings. If it points to a NULL pointer, the list will be allocated, else it will be re-allocated. After the function returns, it will contain the names of all sections in the current configuration. Use free_config_entries to free the allocated memory again. See list_config_entries for more information and an example how to use it.</p> <h2>RETURN VALUE</h2>
<p>Returns the number of valid strings in the names array.</p>
 <h2>SEE ALSO</h2>
<p><b>list_config_entries</b>(3alleg4), <b>set_config_file</b>(3alleg4), <b>get_config_string</b>(3alleg4), <b>free_config_entries</b>(3alleg4)</p>
